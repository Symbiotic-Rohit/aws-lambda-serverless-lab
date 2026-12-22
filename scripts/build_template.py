"""Inject the Lambda source files into the CloudFormation template.

Usage:
  python scripts/build_template.py           write cloudformation/lambda-api.yaml
  python scripts/build_template.py --check   fail if the yaml is out of date
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 4096  # CloudFormation limit for inline (ZipFile) code
INDENT = " " * 10


def indent(code):
    lines = code.rstrip("\n").split("\n")
    return "\n".join(INDENT + line if line.strip() else "" for line in lines)


def build():
    template = (ROOT / "cloudformation" / "lambda-api.template").read_text(encoding="utf-8")
    for marker, rel in (("__HELLO_CODE__", "src/hello/handler.py"),
                        ("__TASKS_CODE__", "src/tasks/handler.py")):
        code = (ROOT / rel).read_text(encoding="utf-8")
        if len(code) > LIMIT:
            sys.exit(f"{rel} is {len(code)} characters; inline limit is {LIMIT}")
        template = template.replace(marker, indent(code))
    return template


def main():
    target = ROOT / "cloudformation" / "lambda-api.yaml"
    built = build()
    if "--check" in sys.argv:
        if not target.exists() or target.read_text(encoding="utf-8") != built:
            sys.exit("cloudformation/lambda-api.yaml is out of date. "
                     "Run: python scripts/build_template.py")
        print("lambda-api.yaml is up to date")
        return
    target.write_text(built, encoding="utf-8")
    print(f"Wrote {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
