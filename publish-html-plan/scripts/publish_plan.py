#!/usr/bin/env python3
"""Copy an HTML report into hostedPlanes, update its index, and deploy."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote


class TitleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "title":
            self.in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.parts.append(data)

    @property
    def title(self) -> str:
        return " ".join(" ".join(self.parts).split())


def parse_args() -> argparse.Namespace:
    default_root = os.environ.get(
        "HOSTED_PLANS_ROOT",
        str(Path.home() / "dev" / "hostedPlanes"),
    )
    default_base_url = os.environ.get(
        "HOSTED_PLANS_URL",
        "https://hosted-planes.vercel.app",
    )
    parser = argparse.ArgumentParser(
        description="Archive an HTML plan, update the plans index, and deploy it.",
    )
    parser.add_argument("source", type=Path, help="HTML file to publish")
    parser.add_argument(
        "--working-dir",
        type=Path,
        default=Path.cwd(),
        help="Project directory where the agent produced the report",
    )
    parser.add_argument(
        "--archive-root",
        type=Path,
        default=Path(default_root),
        help="hostedPlanes project root",
    )
    parser.add_argument(
        "--base-url",
        default=default_base_url,
        help="Public URL of the hostedPlanes archive",
    )
    parser.add_argument("--title", help="Override the document's HTML title")
    parser.add_argument(
        "--no-deploy",
        action="store_true",
        help="Update the local archive without running Vercel",
    )
    return parser.parse_args()


def document_title(source: Path, override: str | None) -> str:
    if override and override.strip():
        return override.strip()
    parser = TitleParser()
    parser.feed(source.read_text(encoding="utf-8"))
    return parser.title or source.stem.replace("-", " ").replace("_", " ").title()


def slugify(value: str) -> str:
    value = value.lower().encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return (value or "html-plan")[:72].rstrip("-")


def unique_destination(plan_dir: Path, timestamp: datetime, title: str) -> Path:
    stem = f"{timestamp:%Y%m%d-%H%M%S}-{slugify(title)}"
    destination = plan_dir / f"{stem}.html"
    counter = 2
    while destination.exists():
        destination = plan_dir / f"{stem}-{counter}.html"
        counter += 1
    return destination


def update_index(index_path: Path, entry: dict[str, str]) -> None:
    source = index_path.read_text(encoding="utf-8")
    pattern = re.compile(
        r'(<script\b[^>]*\bid=["\']plan-data["\'][^>]*>)(.*?)(</script>)',
        re.DOTALL | re.IGNORECASE,
    )
    match = pattern.search(source)
    if not match:
        raise RuntimeError(f"Could not find #plan-data in {index_path}")

    try:
        entries = json.loads(match.group(2))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid plan data in {index_path}: {error}") from error

    entries = [item for item in entries if item.get("href") != entry["href"]]
    entries.append(entry)
    entries.sort(key=lambda item: item["published_at"], reverse=True)
    encoded = json.dumps(entries, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    replacement = f"{match.group(1)}\n{encoded}\n  {match.group(3)}"
    updated = source[: match.start()] + replacement + source[match.end() :]

    temporary = index_path.with_suffix(".html.tmp")
    temporary.write_text(updated, encoding="utf-8")
    temporary.replace(index_path)


def deploy(archive_root: Path) -> None:
    if shutil.which("vercel") is None:
        raise RuntimeError("Vercel CLI is not installed or is not on PATH")
    subprocess.run(
        ["vercel", "--prod", "--yes"],
        cwd=archive_root,
        check=True,
    )


def direct_plan_url(base_url: str, href: str) -> str:
    return f"{base_url.rstrip('/')}/{quote(href, safe='/')}"


def main() -> int:
    args = parse_args()
    source = args.source.expanduser().resolve()
    working_dir = args.working_dir.expanduser().resolve()
    archive_root = args.archive_root.expanduser().resolve()
    index_path = archive_root / "index.html"
    plan_dir = archive_root / "plans"

    if not source.is_file():
        raise FileNotFoundError(f"HTML source does not exist: {source}")
    if source.suffix.lower() not in {".html", ".htm"}:
        raise ValueError(f"Expected an HTML file, got: {source.name}")
    if not working_dir.is_dir():
        raise NotADirectoryError(f"Working directory does not exist: {working_dir}")
    if not index_path.is_file():
        raise FileNotFoundError(f"Archive index does not exist: {index_path}")

    title = document_title(source, args.title)
    published_at = datetime.now().astimezone()
    plan_dir.mkdir(parents=True, exist_ok=True)

    if source.parent == plan_dir.resolve():
        destination = source
    else:
        destination = unique_destination(plan_dir, published_at, title)
        shutil.copy2(source, destination)

    entry = {
        "title": title,
        "href": f"plans/{destination.name}",
        "workspace": working_dir.name or str(working_dir),
        "workspace_path": str(working_dir),
        "published_at": published_at.isoformat(timespec="seconds"),
    }
    plan_url = direct_plan_url(args.base_url, entry["href"])

    try:
        update_index(index_path, entry)
    except Exception:
        if destination != source:
            destination.unlink(missing_ok=True)
        raise

    print(f"Archived: {destination}")
    print(f"Workspace: {working_dir}")
    print(f"Index: {index_path}")

    if args.no_deploy:
        print("Deployment skipped (--no-deploy).")
        print(f"Plan URL (not deployed): {plan_url}")
    else:
        deploy(archive_root)
        print(f"Plan URL: {plan_url}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"publish-html-plan: {error}", file=sys.stderr)
        raise SystemExit(1) from error
