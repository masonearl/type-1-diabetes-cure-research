"""Compare public trial metadata. Changes require human review, never automatic claims."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "data/registry.json"


def collect(nct, directory=None):
    if not re.fullmatch(r'NCT\d{8}', nct):
        raise ValueError("Invalid study ID")
    if directory:
        study = json.loads((directory / (nct + ".json")).read_text())
    else:
        request = Request("https://clinicaltrials.gov/api/v2/studies/" + nct,
                          headers={"User-Agent": "T1D-Evidence-Review/1.0 (public metadata)"})
        with urlopen(request, timeout=25) as response:
            study = json.load(response)
    p = study["protocolSection"]
    if p["identificationModule"]["nctId"] != nct:
        raise ValueError("Registry returned the wrong trial")
    status = p["statusModule"]
    outcomes = p["outcomesModule"]
    return {
        "updated": status["lastUpdatePostDateStruct"]["date"],
        "status": status["overallStatus"],
        "enrollment": p["designModule"]["enrollmentInfo"],
        "registry_results": study["hasResults"],
        "primary_outcome_sha256": fingerprints(outcomes["primaryOutcomes"]),
        "secondary_outcome_sha256": fingerprints(outcomes.get("secondaryOutcomes", [])),
    }


def fingerprints(outcomes):
    digests = []
    for outcome in outcomes:
        body = json.dumps(outcome, sort_keys=True).encode()
        digests.append(hashlib.sha256(body).hexdigest())
    return digests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, help="Use local NCT*.json API responses")
    parser.add_argument("--candidate", action="store_true", help="Print proposed JSON to stdout")
    args = parser.parse_args()
    studies = json.loads((ROOT / "data/evidence.json").read_text())
    ids = sorted({s["trial"] for s in studies if "trial" in s})
    new = json.dumps({nct: collect(nct, args.directory) for nct in ids}, indent=2) + "\n"
    if args.candidate:
        print(new, end="")
        return
    before = BASE.read_text()
    if before != new:
        print("".join(difflib.unified_diff(before.splitlines(True), new.splitlines(True),
                                           "reviewed", "registry")), end="")
        print("Review the affected records and version histories before updating.")
        raise SystemExit(1)
    print(f"{len(ids)} records match the selected fields of the reviewed snapshot.")


if __name__ == "__main__":
    main()
