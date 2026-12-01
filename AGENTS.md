# Project instructions

This repository holds a take-home assignment for the Python Programmer / Seznam AI RAG role. Use [the original assignment](docs/szn_rag_2027-zadani.pdf) as the source of truth. Keep the two tasks independent and keep deliverables under `szn_ai_2027/hajek_martin/`.

## Task 01: Python CLI

- Put the implementation in `task01/solution.py`. Target Python 3.15 on Ubuntu 26.04 and use only the standard library.
- Expose `solution(numbers)` for import. Return the largest valid group size without reading command-line input or printing on import.
- Accept 1 to 100,000 two-digit numbers on the command line. On success, print only the group size to stdout and exit with status zero. On error, print a human-readable message to stderr and exit with a nonzero status.
- Treat repeated values as separate input elements. Every pair in the chosen group must share at least one digit. Do not assume that one digit must occur in every member of the group.
- Keep the implementation readable and suitable for the largest input. Explain the algorithm, why it is correct, and its time and space complexity in `task01/README.md`.
- Check the three examples from the PDF through the import API. Check the CLI's exit status and output streams on valid and invalid input. Also check a group such as `[12, 23, 13]`, which has no digit common to all its members.

## Task 02: RAG analysis

- Write about one to two standard pages in `task02/README.md`. This task asks for analysis, not a RAG implementation.
- Cover the chatbot request, intent detection and routing, data source interfaces, and how the RAG returns useful evidence and results to the chatbot.
- Use the examples `Španělsko vs Francie` and `neštěstí Španělsko` to make the routing decisions concrete.

## Submission

- Keep the root README accurate. Mark work as complete only after it exists and has been checked.
- The archive must be named `szn_ai_2027-hajek_martin.tar.xz`. Keep repository notes, the assignment PDF, and generated files out of the archive.
- When a deliverable changes, follow the [package-submission skill](.agents/skills/package-submission/SKILL.md) and include the refreshed archive from `release/` with the change.
