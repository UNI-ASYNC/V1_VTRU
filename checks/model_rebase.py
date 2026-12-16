"""Illustrative integer calculations for archived ProcessRebase(). No live or historical state is inferred."""
import csv, sys
from decimal import Decimal as D
from pathlib import Path
DEN = 100000000

def eligible_count_step(rbx, successes, tx):
    """Evaluate one 17280-block boundary using the prior epoch's count."""
    goal = 10000 + 100 * successes
    ratio = min(125, tx * 100 // goal)
    if ratio >= 75 and 60000000 * rbx < 250000000 * DEN:
        return (rbx * (DEN + 87671 * ratio // 100) // DEN, successes + 1)
    return (rbx, successes)

def model(path):
    with path.open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['scenario', 'first_epoch_tx', 'first_target', 'first_index', 'first_change_percent', '365_epoch_index', '365_epoch_change_percent', 'units_after_365_per_1000', 'interpretation'])
        for label, count, pct in [('miss', 7499, None), ('minimum', 7500, 75), ('target', 10000, 100), ('upper weighting', 12500, 125), ('above weighting', 14000, 140)]:
            r, n = (DEN, 0)
            for j in range(365):
                t = count if pct is None else (10000 + 100 * n) * pct // 100
                r, n = eligible_count_step(r, n, t)
                if j == 0:
                    first = r
            w.writerow([label, count, 10000, first, D(first - DEN) / 10 ** 6, r, D(r - DEN) / 10 ** 6, D(r) / 10 ** 5, 'Illustration only. Constant fraction of changing goal for 365 boundaries.'])
    assert eligible_count_step(DEN, 0, 7499) == (DEN, 0)
    assert eligible_count_step(DEN, 0, 10000) == (100087671, 1)
    assert eligible_count_step(DEN, 0, 12500) == eligible_count_step(DEN, 0, 14000)
if __name__ == '__main__':
    model(Path(sys.argv[1]))
