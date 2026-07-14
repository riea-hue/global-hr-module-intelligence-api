import argparse
import json
from pathlib import Path

from app.main import create_app


OUTPUT_PATH = Path("openapi/openapi.json")


def normalized_openapi() -> str:
    return json.dumps(
        create_app().openapi(),
        indent=2,
        sort_keys=True,
        ensure_ascii=False,
    ) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = normalized_openapi()
    if args.check:
        if not OUTPUT_PATH.exists() or OUTPUT_PATH.read_text(encoding="utf-8") != content:
            raise SystemExit("OpenAPI snapshot is out of date.")
        print("OpenAPI snapshot is current.")
        return
    OUTPUT_PATH.write_text(content, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
