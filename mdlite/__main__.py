import argparse
import sys

from . import convert


def main():
    p = argparse.ArgumentParser(description="Convert Markdown to HTML")
    p.add_argument("file", nargs="?", help="Markdown file (default: read stdin)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read()
    print(convert(text))


if __name__ == "__main__":
    main()
