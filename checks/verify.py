"""Run from any directory using Python 3.10+ and a complete checkout. No network."""
import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import model_rebase as reb
from opening import DATA, require, verify

ROOT = DATA.parent


def rows(path):
    with (DATA / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class EvidenceTests(unittest.TestCase):
    def test_01_headers_and_membership(self):
        for filename, rebuilt in verify().items():
            self.assertEqual(rebuilt, (DATA / filename).read_text())

    def test_02_changed_header_is_rejected(self):
        obj = json.loads((DATA / "opening-proofs.json").read_text())
        obj["headers"][1]["timestamp"] = "0x1"
        with self.assertRaisesRegex(ValueError, "header"):
            verify(obj)

    def test_03_missing_proof_is_rejected(self):
        obj = json.loads((DATA / "opening-proofs.json").read_text())
        next(iter(obj["sample"].values()))["proofs"]["0"] = []
        with self.assertRaisesRegex(ValueError, "unproven link"):
            verify(obj)

    def test_04_rebase_boundaries(self):
        step, base = reb.eligible_count_step, reb.DEN
        self.assertEqual(step(base, 0, 7499), (base, 0))
        self.assertEqual(step(base, 0, 7500), (100065753, 1))
        self.assertEqual(step(base, 0, 10000), (100087671, 1))
        self.assertEqual(step(base, 0, 12500), step(base, 0, 14000))
        self.assertEqual(step(base, 1, 7500), (base, 1))
        self.assertEqual(step(416666667, 0, 12000), (416666667, 0))
        self.assertEqual(D("0.087671") * 365, D("31.999915"))

    def test_05_rebase_table(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.csv"
            reb.model(target)
            self.assertEqual(target.read_text(), (DATA / "rebase-model.csv").read_text())

    def test_06_pinksale_display(self):
        raised, soft, hard = D("53919.952"), D(200000), D(800000)
        self.assertEqual(raised * 100 / soft, D("26.959976"))
        self.assertEqual(raised * 100 / hard, D("6.739994"))
        self.assertEqual(soft - raised, D("146080.048"))
        self.assertEqual(raised * 20, D("1078399.04"))
        self.assertEqual(D("14921600.9606") - (16000000 - raised * 20), D("0.0006"))
        self.assertEqual(hard * D("0.51") * 18, 7344000)

    def test_07_terms_arithmetic(self):
        self.assertEqual(D("0.83") * 180, D("149.4"))
        self.assertEqual(150 * 20000, 3000000)
        self.assertEqual(1500 + 2000 + 2500, 6000)
        self.assertEqual(D("25000000") / D(10)**6, 25)

    def test_08_wrapper_comparison(self):
        for height in ("0", "1"):
            calls = {r["call"]: D(r["units_if_18_decimals"]) for r in rows("supply-reads.csv")
                     if r["block"] == height and r["registry_label"] == "wVTRU"}
            self.assertEqual(calls["nativeBalance"] - calls["totalSupply()"], D("6965.376524569135367034"))

    def test_09_tracker_dates(self):
        dates = rows("snapshot-dates.csv")
        lookup = {r["provider_label"]: (r["start_date"], r["end_date"]) for r in dates}
        self.assertEqual((len(lookup), len(set(lookup.values()))), (29, 6))
        items = rows("tracker-coverage.csv")
        self.assertEqual(len(set((r["group"], r["tracker_label"]) for r in items)), 84)
        self.assertEqual(len(set(r["group"] for r in items)), 12)
        self.assertEqual(Counter(r["schedule_match"] for r in items), {
            "no specific schedule match": 59, "named in schedule": 14,
            "label normalized": 7, "possible family only": 3, "claims only, balance date unresolved": 1})
        for r in items:
            self.assertEqual((r["from"], r["through"]), lookup.get(r["schedule_label"], ("", "")))
        self.assertEqual(lookup["SEVO claims"], ("2025-12-31", "2025-12-31"))
        self.assertNotEqual(lookup["SEP"], lookup["SEPER"])

    def test_10_research_registers(self):
        refs = {r["id"] for r in rows("sources.csv")}
        self.assertEqual(len(refs), 74)
        legacy = rows("legacy-custody-register.csv")
        self.assertEqual(len({r["id"] for r in legacy}), 9)
        for r in legacy:
            self.assertLessEqual(set(r["source_ids"].split()), refs)
        self.assertEqual(sum("0x0A372DA8afdA0714dA7a49198946Fad438E3d9Ac" in r["observation"] for r in legacy), 1)
        questions = rows("questions.csv")
        ids = {q["ID"] for q in questions}
        self.assertEqual(len(questions), 73)
        self.assertEqual(len(ids), 73)
        self.assertEqual(sum(q[:2] in ("QW", "QS", "QE", "QN", "QR")
                             or q in {"QX07", "QX08", "QX09", "QX10"} for q in ids), 29)
        for file, field in [("questions.csv", "starting_sources"), ("asset-register.csv", "sources_or_leads"),
                            ("tracker-coverage.csv", "sources"), ("snapshot-dates.csv", "source")]:
            for r in rows(file):
                self.assertLessEqual(set(r[field].split()), refs)
        self.assertEqual(len(rows("asset-register.csv")), 35)
        self.assertEqual({r["symbol"] for r in rows("sabong-collections.csv")}, {"SHAT", "SEPER", "SEP", "S3U"})

    def test_11_history_and_coverage(self):
        history = rows("scope-history.csv")
        self.assertEqual(len({r["commit"] for r in history}), 222)
        self.assertEqual(sum(r["first_matching_term"].lower() in ("sabong", "sevo") for r in history), 3)
        self.assertEqual(len(rows("techbubble-repositories.csv")), 56)
        self.assertEqual(len(rows("repository-path-review.csv")), 20)
        self.assertEqual(len(rows("source-pins.csv")), 14)
        cov = rows("deployment-coverage.csv")
        counts = Counter((r["class"], r["archived_code_read"]) for r in cov)
        self.assertEqual(counts, {("proxy", "code"): 18, ("implementation", "code"): 80,
                                  ("implementation", "outside sample"): 109})
        self.assertEqual(sum(r["tx_lookup"] == "null" for r in cov), 10)

    def test_12_inventory(self):
        with (ROOT / "PUBLICATION_INVENTORY.csv").open(encoding="utf-8", newline="") as handle:
            manifest = list(csv.DictReader(handle))
        self.assertGreater(len(manifest), 20)
        for r in manifest:
            file = (ROOT / r["path"]).resolve()
            require(file.is_relative_to(ROOT), "manifest path")
            data = file.read_bytes()
            self.assertEqual(str(len(data)), r["bytes"], r["path"])
            self.assertEqual(hashlib.sha256(data).hexdigest(), r["sha256"], r["path"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
