"""Git plumbing for sync.py and publish.py.

Both repositories hold gigabytes of pictures and video, so nothing is checked
out: trees are compared by blob ids, and only the blobs that are really needed
are fetched (clones made with --filter=blob:none work, and so do full ones)."""
from __future__ import annotations

import os
import subprocess
import tempfile


def _path(b):
    return b.decode("utf-8", "surrogateescape")


class Repo:
    def __init__(self, path):
        self.path = os.path.abspath(path)

    def git(self, *args, input=None, env=None, check=True):
        r = subprocess.run(["git", "-C", self.path, *args], input=input, capture_output=True,
                           env={**os.environ, **env} if env else None)
        if check and r.returncode:
            raise RuntimeError(f"git {' '.join(args[:3])} in {self.path}: {r.stderr.decode('utf-8', 'replace').strip()}")
        return r.stdout if check else r

    def rev(self, name):
        return self.git("rev-parse", "--verify", name + "^{commit}").decode().strip()

    def ensure_commit(self, sha):
        """Have this commit and its trees (a shallow clone may lack them)."""
        if sha not in self.local_objects():
            self.git("fetch", "-q", "--no-tags", "--depth=1", "--filter=blob:none", "origin", sha)

    def tree(self, rev):
        """{path: blob id} of a commit."""
        out = {}
        for rec in self.git("ls-tree", "-r", "-z", "--full-tree", rev).split(b"\0"):
            if rec:
                head, path = rec.split(b"\t", 1)
                out[_path(path)] = head.split()[2].decode()
        return out

    def index(self):
        """{path: blob id} of the index."""
        out = {}
        for rec in self.git("ls-files", "-s", "-z").split(b"\0"):
            if rec:
                head, path = rec.split(b"\t", 1)
                out[_path(path)] = head.split()[1].decode()
        return out

    def local_objects(self):
        out = self.git("cat-file", "--batch-all-objects", "--batch-check=%(objectname)", "--unordered")
        return set(out.decode().split())

    def prefetch(self, oids):
        """Fetch the missing blobs in one request, not one by one."""
        if self.git("config", "--get", "remote.origin.promisor", check=False).stdout.strip() != b"true":
            return
        need = sorted(set(oids) - self.local_objects())
        for i in range(0, len(need), 5000):
            self.git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin", "--no-tags",
                     "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "--stdin",
                     input="".join(o + "\n" for o in need[i:i + 5000]).encode())

    def read(self, oids):
        """{blob id: bytes}. Meant for text: keep the list small for media."""
        oids = sorted(set(oids))
        if not oids:
            return {}
        self.prefetch(oids)
        data = self.git("cat-file", "--batch", input="".join(o + "\n" for o in oids).encode())
        out, pos = {}, 0
        for o in oids:
            nl = data.index(b"\n", pos)
            head = data[pos:nl].split()
            if len(head) != 3:
                raise RuntimeError(f"{self.path}: no object {o}")
            size = int(head[2])
            out[o] = data[nl + 1:nl + 1 + size]
            pos = nl + 1 + size + 1
        return out

    def add_blob(self, data):
        return self.git("hash-object", "-w", "--stdin", input=data).decode().strip()

    def add_blobs(self, items):
        """[bytes, …] → [blob id, …], all in one git process."""
        with tempfile.TemporaryDirectory() as tmp:
            names = []
            for i, data in enumerate(items):
                names.append(os.path.join(tmp, str(i)))
                with open(names[-1], "wb") as f:
                    f.write(data)
            out = self.git("hash-object", "-w", "--no-filters", "--stdin-paths",
                           input="".join(n + "\n" for n in names).encode())
        return out.decode().split()

    def update_index(self, changes, env=None):
        """changes: {path: blob id, or None to delete}."""
        rec = b"".join(
            (f"100644 {o}\t" if o else "0 " + "0" * 40 + "\t").encode() + p.encode("utf-8", "surrogateescape") + b"\0"
            for p, o in changes.items())
        self.git("update-index", "-z", "--index-info", input=rec, env=env)

    def commit_on(self, parent, changes, message):
        """A commit on top of parent with these files changed; the working
        tree, the index and the branches of the repository stay as they are."""
        with tempfile.TemporaryDirectory() as tmp:
            env = {"GIT_INDEX_FILE": os.path.join(tmp, "index")}
            self.git("read-tree", parent, env=env)
            self.update_index(changes, env=env)
            # --missing-ok: else git downloads every picture of a clone without files
            tree = self.git("write-tree", "--missing-ok", env=env).decode().strip()
        return self.git("commit-tree", tree, "-p", parent, "-F", "-", input=message.encode()).decode().strip()


def merge3(base, ours, theirs):
    """Text merge of three byte strings; None when both sides changed the same lines."""
    with tempfile.TemporaryDirectory() as tmp:
        names = []
        for n, data in (("ours", ours), ("base", base), ("theirs", theirs)):
            names.append(os.path.join(tmp, n))
            with open(names[-1], "wb") as f:
                f.write(data)
        r = subprocess.run(["git", "merge-file", "-p", "-q", *names], capture_output=True)
    return r.stdout if r.returncode == 0 else None
