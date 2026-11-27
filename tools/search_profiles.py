"""Inspect or select a saved search filter without rewriting search policies."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".claude/skills/job-scraper/search-profiles.json"
LANES = {"LOCAL_SWITZERLAND_TRAVEL", "GLOBAL_REMOTE_WITH_TRAVEL", "ASIA_RELOCATION_WITH_TRAVEL"}
GROUPS = {
    "procurement_supplier", "commercial_projects", "customer_service_projects",
    "sales_accounts_products", "digital_automation", "mixed_supplier_quality",
    "selective_engineer",
}


def load_config(path: Path = CONFIG) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Unsupported search-profile schema")
    profiles = data.get("profiles")
    if not isinstance(profiles, dict) or not profiles:
        raise ValueError("No search profiles configured")
    if data.get("active_profile_id") not in profiles:
        raise ValueError("Unknown active search profile")
    for profile_id, profile in profiles.items():
        if not isinstance(profile, dict) or not profile.get("label"):
            raise ValueError(f"Invalid profile: {profile_id}")
        for field, allowed in (("enabled_lanes", LANES), ("role_groups", GROUPS)):
            values = profile.get(field)
            if not isinstance(values, list) or not values:
                raise ValueError(f"{profile_id}: missing {field}")
            if any(not isinstance(value, str) or value not in allowed for value in values):
                raise ValueError(f"{profile_id}: invalid {field}")
            if len(values) != len(set(values)):
                raise ValueError(f"{profile_id}: duplicate {field}")
    return data


def resolve_profile(profile_id: str | None = None, path: Path = CONFIG) -> dict:
    data = load_config(path)
    selected = profile_id or data["active_profile_id"]
    if selected not in data["profiles"]:
        raise ValueError(f"Unknown search profile: {selected}")
    return {"profile_id": selected, **data["profiles"][selected]}


def set_active(profile_id: str, path: Path = CONFIG) -> dict:
    original = path.read_bytes()
    data = load_config(path)
    if path.read_bytes() != original:
        raise ValueError("Search profiles changed concurrently; retry selection")
    if profile_id not in data["profiles"]:
        raise ValueError(f"Unknown search profile: {profile_id}")
    if data["active_profile_id"] != profile_id:
        data["active_profile_id"] = profile_id
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False) as handle:
                temporary = Path(handle.name)
                json.dump(data, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            if path.read_bytes() != original:
                raise ValueError("Search profiles changed concurrently; retry selection")
            os.replace(temporary, path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    return resolve_profile(path=path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List saved profiles and the active selection")
    show = commands.add_parser("show", help="Resolve a profile without changing the active selection")
    show.add_argument("profile_id", nargs="?")
    use = commands.add_parser("use", help="Persist the active profile; preserve both saved definitions")
    use.add_argument("profile_id")
    args = parser.parse_args()
    try:
        if args.command == "list":
            data = load_config()
            result = {"active_profile_id": data["active_profile_id"], "profiles": data["profiles"]}
        elif args.command == "show":
            result = resolve_profile(args.profile_id)
        else:
            result = set_active(args.profile_id)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (ValueError, OSError) as error:
        parser.exit(2, f"Search profile error: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
