#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the entry text for the make.fun bounty
u-gabrieldo-one-shot-typescript-prompt-formula-7166b351 to
/output/entry.txt. Pure standard library, deterministic output.
"""

import os

ENTRY = (
    "ROLE: senior TS dev. GOAL: one clean, runnable TypeScript app in a "
    "single pass. CONTEXT: stack, entry file, no existing code. RULES: "
    "1) Plan types first: strict interfaces, no any. 2) One file per "
    "concern, max 150 lines each. 3) No placeholder TODOs; every function "
    "implemented. 4) Handle errors at boundaries, never swallow. 5) npm "
    "run build + test must pass before answering. OUTPUT: file tree, full "
    "code per file, install + run commands. VERIFY: list 3 edge cases "
    "tested and the exact command output."
)


def main():
    # Write the entry verbatim; the gate counts characters, so no
    # trailing newline is added beyond the entry text itself.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
