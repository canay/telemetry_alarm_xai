# Preregistration of an experiment on channel evidence in spacecraft telemetry (F07-RR-002)

Published before the main run.

`PREREGISTRATION.md` states the rules of the experiment: a method that decides when an anomaly detector's explanation may shorten the list of channels to inspect, the comparison of the detector's evidence with a measure that needs no detector, and what will be reported for each outcome.

The package holds no telemetry, no label file, no result of the main run, and no detection value of the pilot run.

| File | Content |
|---|---|
| `PREREGISTRATION.md` | The rules, in one text |
| `hashes/BOUND_FILES.tsv` | SHA-256 of the full texts and of further files that were fixed with them. They will be opened with the article |
| `hashes/PROGRAM_FILES.sha256` | SHA-256 of the 202 program files. The code will be opened with the article |
| `hashes/ENVIRONMENT.tsv` | SHA-256 of the software environments |
| `PUBLIC_PACKAGE_MANIFEST.json`, `SHA256SUMS.txt` | The files of this package and their hashes |

Data: ESA Anomaly Detection Benchmark, Zenodo record 15237121. Check the files with `sha256sum -c SHA256SUMS.txt` in this folder.
