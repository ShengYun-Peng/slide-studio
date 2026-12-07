"""Check the shared source archive without Git or the original defense folder."""

import hashlib
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReferencePackChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(
            (ROOT / "assets/reference/provenance.json").read_text(encoding="utf-8")
        )

    def packaged_file(self, reference):
        path = Path(reference)
        self.assertFalse(path.is_absolute(), reference)
        resolved = (ROOT / path).resolve()
        self.assertTrue(resolved.is_relative_to(ROOT), reference)
        self.assertTrue(resolved.is_file(), reference)
        return resolved

    def test_originals_and_shared_assets_match_provenance(self):
        seen = set()
        for record in self.manifest["records"]:
            with self.subTest(record=record["id"]):
                self.assertNotIn(record["id"], seen)
                seen.add(record["id"])
                data = self.packaged_file(record["path"]).read_bytes()
                self.assertEqual(len(data), record["bytes"])
                self.assertEqual(hashlib.sha256(data).hexdigest(), record["packaged_sha256"])

    def test_all_recipes_have_available_supported_routes(self):
        catalog = {
            item["id"]: item
            for item in json.loads((ROOT / "scenes/catalog.json").read_text(encoding="utf-8"))
        }
        recipe_ids = {
            record["id"] for record in self.manifest["records"]
            if record["path"].startswith("assets/reference/recipes/")
        }
        routes = self.manifest["recipe_routes"]
        self.assertEqual({route["record_id"] for route in routes}, recipe_ids)
        self.assertEqual(len(routes), len(recipe_ids))
        for route in routes:
            self.assertTrue(route["scene_ids"])
            for scene_id in route["scene_ids"]:
                with self.subTest(recipe=route["record_id"], scene=scene_id):
                    scene = catalog[scene_id]
                    for field in ("config", "renderer", "demo", "poster"):
                        self.packaged_file(scene[field])
                    self.packaged_file(f"scenes/{scene_id}/USAGE.md")

    def test_archive_documentation_is_packaged(self):
        for reference in self.manifest["documentation"]:
            with self.subTest(document=reference):
                self.assertTrue(self.packaged_file(reference).read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    unittest.main()
