"""校对本地资料清单。"""
import argparse
from hashlib import sha256
import json
from pathlib import Path


def inspect(directory):
    directory = directory.resolve()
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    for key, digest in sorted(manifest["files"].items()):
        file = (directory / key).resolve()
        if not file.is_relative_to(directory):
            raise ValueError(f"资料路径不在目录范围内：{key}")
        contents = file.read_text(encoding="utf-8")
        if sha256(contents.encode()).hexdigest() != digest:
            raise ValueError(f"清单与资料不一致：{key}")
        if file.suffix == ".json":
            json.loads(contents)
        yield key


def main():
    cli = argparse.ArgumentParser(description="校对本地源文件与演练清单")
    cli.add_argument("directory", type=Path)
    for name in inspect(cli.parse_args().directory):
        print(name)


if __name__ == "__main__":
    main()
