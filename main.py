#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun round-3 FINAL revision.

Writes the entry text to /output/entry.txt and prints it.
Pure stdlib, deterministic. The gate is the product: no green gate, no ship.
"""
import os

ENTRY = (
    "ROLE: senior TS dev. SHIP [FEATURE] as a clean, runnable TypeScript app "
    "in ONE pass. CONTEXT: stack=[STACK], entry=[ENTRY], no existing code. "
    "RULES: 1) Types first: strict interfaces, no any, no as, no @ts-ignore. "
    "2) One file per concern, max 150 lines. 3) No TODOs, no stubs, every "
    "function implemented. 4) Errors handled at boundaries with Result<T,E>; "
    "never swallow. 5) GATE before answering: tsc --noEmit && eslint . && "
    "npm test \u2014 fix failures, re-run, max 3 loops. OUTPUT: file tree, full "
    "code per file, install + run commands. PROOF: paste the exact gate "
    "output; if the gate still fails after 3 loops, say so and ship nothing "
    "\u2014 never claim 'done' on a red build."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
