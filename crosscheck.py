#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["python-stdnum>=2.0", "iban-generator"]
#
# [tool.uv.sources]
# iban-generator = { path = "../", editable = true }
# ///
"""Human-readable report comparing this generator against python-stdnum.

`tests/test_crosscheck.py` asserts the same invariants for CI; this prints the
per-country picture for a person to read. Run it directly -- the PEP 723 block
above tells uv what to install, so no virtualenv is needed:

    ./tools/crosscheck.py
"""

from __future__ import annotations

import random
from collections import defaultdict

from stdnum import iban as stdnum_iban
from stdnum.exceptions import ValidationError

from iban_generator import countries, generate

SAMPLES_PER_COUNTRY = 100


def survey(samples: dict[str, list[str]], *, check_country: bool) -> dict[str, int]:
    """Count, per country, how many IBANs stdnum rejects."""
    failures: dict[str, int] = defaultdict(int)
    for code, batch in samples.items():
        for iban in batch:
            try:
                stdnum_iban.validate(iban, check_country=check_country)
            except ValidationError:
                failures[code] += 1
    return dict(failures)


def main() -> int:
    """Print the comparison. Non-zero if stdnum disputes our layout or check digits."""
    rng = random.Random("crosscheck")
    samples = {
        spec.code: [generate(spec.code, rng) for _ in range(SAMPLES_PER_COUNTRY)]
        for spec in countries()
    }
    total = sum(len(batch) for batch in samples.values())

    # check_country=False isolates what this package implements: layout + mod-97.
    # check_country=True additionally verifies national checksums inside the BBAN.
    layout_only = survey(samples, check_country=False)
    national = survey(samples, check_country=True)

    print(f"IBANs cross-checked against python-stdnum : {total}")
    print(f"countries                                 : {len(samples)}")
    print()
    print(f"[layout + mod-97]     countries failing : {layout_only or 'none'}")
    print(f"[+ national checksum] countries failing : {len(national)}/{len(samples)}")
    if national:
        print(f"  {', '.join(sorted(national))}")
        print()
        print("  Expected: these embed a national checksum in the BBAN, which this")
        print("  generator fills randomly. See NATIONAL_CHECKSUM_COUNTRIES.")
    return 0 if not layout_only else 1


if __name__ == "__main__":
    raise SystemExit(main())
