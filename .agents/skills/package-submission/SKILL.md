---
name: package-submission
description: Use when the Seznam task01 or task02 deliverables change, or when the submission archive needs to be built or checked.
---

# Package the submission

From the repository root, run `python scripts/package_submission.py` after changing an assignment deliverable. Use `python3` if that is the Python command on the current system.

Run `python scripts/package_submission.py --check` to check that `release/szn_ai_2027-hajek_martin.tar.xz` matches the deliverables. The script includes only the three required files. Changes outside the submission tree do not need an archive rebuild.

Include the refreshed tarball in the same commit or pull request as the changed deliverables. Packaging alone does not authorize a push or release.
