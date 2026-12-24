"""Reading and writing content files: index.md = YAML front matter + body."""
from __future__ import annotations

import os
import re

import yaml


class _Loader(getattr(yaml, "CSafeLoader", yaml.SafeLoader)):
    """SafeLoader (the C one when there is one: 5 times faster) that keeps
    dates and times as plain strings."""


# no implicit timestamps: "2026-11-03" and "2026-11-03T20:11:27+00:00" stay text
_Loader.yaml_implicit_resolvers = {
    k: [(tag, rx) for tag, rx in v if tag != "tag:yaml.org,2002:timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, s):
    style = "|" if "\n" in s else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", s, style=style)


_Dumper.add_representer(str, _str)


def load_yaml(text: str):
    return yaml.load(text, Loader=_Loader)


def dump_yaml(data) -> str:
    return yaml.dump(data, Dumper=_Dumper, allow_unicode=True, sort_keys=False,
                     width=100000, default_flow_style=False)


FM_RE = re.compile(r"\A---\n(.*?)\n---\n?(.*)\Z", re.S)


def parse(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    return load_yaml(m.group(1)) or {}, m.group(2)


def read(path: str):
    with open(path, encoding="utf-8") as f:
        return parse(f.read())


def render(fm: dict, body: str = "") -> str:
    out = "---\n" + dump_yaml(fm) + "---\n"
    if body:
        out += "\n" + body.lstrip("\n")
        if not out.endswith("\n"):
            out += "\n"
    return out


def write(path: str, fm: dict, body: str = ""):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(render(fm, body))
