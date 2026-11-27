"""Saved filters must switch without losing definitions or changing shared facts."""

import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

from tools import search_profiles


class SavedSearchProfilesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "profiles.json"
        self.data = json.loads(search_profiles.CONFIG.read_text(encoding="utf-8"))
        # Exercise selection on an isolated local default, irrespective of
        # whichever saved filter the user activates in the real workspace.
        self.data["active_profile_id"] = "local_expanded"
        self.path.write_text(json.dumps(self.data), encoding="utf-8")

    def test_default_is_local_expanded_with_no_foreign_lane(self):
        resolved = search_profiles.resolve_profile(path=self.path)
        self.assertEqual("local_expanded", resolved["profile_id"])
        self.assertEqual(["LOCAL_SWITZERLAND_TRAVEL"], resolved["enabled_lanes"])
        self.assertIn("digital_automation", resolved["role_groups"])

    def test_switch_and_restore_preserve_every_saved_definition(self):
        expected = copy.deepcopy(self.data)
        original = search_profiles.set_active("international_original", self.path)
        self.assertEqual(search_profiles.LANES, set(original["enabled_lanes"]))
        self.assertNotIn("digital_automation", original["role_groups"])
        actual = search_profiles.load_config(self.path)
        self.assertEqual(expected["profiles"], actual["profiles"])
        actual["active_profile_id"] = expected["active_profile_id"]
        self.assertEqual(expected, actual)
        search_profiles.set_active("local_expanded", self.path)
        self.assertEqual(expected, search_profiles.load_config(self.path))

    def test_one_run_override_does_not_change_selection_or_file(self):
        before = self.path.read_bytes()
        resolved = search_profiles.resolve_profile("international_original", self.path)
        self.assertIn("ASIA_RELOCATION_WITH_TRAVEL", resolved["enabled_lanes"])
        self.assertEqual(before, self.path.read_bytes())
        self.assertEqual("local_expanded", search_profiles.resolve_profile(path=self.path)["profile_id"])

    def test_unknown_switch_is_rejected_without_mutation(self):
        before = self.path.read_bytes()
        with self.assertRaisesRegex(ValueError, "Unknown search profile"):
            search_profiles.set_active("unrestricted", self.path)
        self.assertEqual(before, self.path.read_bytes())

    def test_corrupt_active_profile_fails_closed(self):
        self.data["active_profile_id"] = "missing"
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unknown active"):
            search_profiles.resolve_profile(path=self.path)

    def test_invalid_scope_cannot_be_selected(self):
        for field, value in (("enabled_lanes", ["EUROPE_RELOCATION"]), ("role_groups", ["field_service"])):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                data["profiles"]["international_original"][field] = value
                self.path.write_text(json.dumps(data), encoding="utf-8")
                before = self.path.read_bytes()
                with self.assertRaises(ValueError):
                    search_profiles.set_active("international_original", self.path)
                self.assertEqual(before, self.path.read_bytes())

    def test_repeated_selection_is_a_noop(self):
        before = self.path.read_bytes()
        search_profiles.set_active("local_expanded", self.path)
        self.assertEqual(before, self.path.read_bytes())

    def test_all_profile_groups_have_unique_query_blocks(self):
        library = (search_profiles.CONFIG.parent / "search-queries.md").read_text(encoding="utf-8")
        groups = re.findall(r"<!-- role-group: ([a-z_]+) -->", library)
        self.assertEqual(len(groups), len(set(groups)))
        self.assertEqual(search_profiles.GROUPS, set(groups))
        for profile in self.data["profiles"].values():
            self.assertLessEqual(set(profile["role_groups"]), set(groups))


if __name__ == "__main__":
    unittest.main()
