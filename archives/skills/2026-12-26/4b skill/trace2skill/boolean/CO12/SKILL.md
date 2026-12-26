---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path contains `payments` directory immediately after `sdk/src/` or `sdk/tests/`.
2. If the path starts with `sdk/tests/`, prioritize directory structure over file extensions.
3. Check for any directory containing `generated`, `v2`, or `models` (at any depth) to determine the module.
4. If the filename ends with `.py`, use the default team.
5. Default to `@example/core` if no conditions are met.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in order:
1. If a: directory after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
2. If b: path starts with `sdk/tests/` → @example/core
3. If c/d/e: any directory component is `generated`, `v2`, or `models` → @example/sdk-tooling
4. If f: filename ends with `.py` → @example/core (default: @example/core if none apply)

## References
Consult a linked note when applicable to the current path.
