---
name: priority-based-path-to-team-mapping
description: |
  Evaluate file paths using a strict priority hierarchy to determine team ownership.
---

# Priority-Based Path-to-Team Mapping

## Purpose
Determine the correct team ownership for a file path by evaluating directory components and filename patterns in a strict priority order.

## When to Use
When analyzing file paths to assign them to teams like @example/payments, @example/sdk-tooling, @example/quality, or @example/core.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop evaluation.
2. **Check condition b**: If the path starts with `sdk/tests/`, proceed to check:
   - If any directory component is `generated`, `v2`, or `models` (conditions c/d/e) **and** the filename ends with `.py` (condition f), assign to `@example/sdk-tooling` and stop.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/core` and stop.
4. **Default**: Assign to `@example/quality`.

## Verification
Confirm that paths meeting condition a are always assigned to `@example/payments`, even if they contain `generated`, `v2`, or `models`. Verify that paths starting with `sdk/tests/` and containing `generated`/`v2`/`models` with `.py` files are assigned to `@example/sdk-tooling`. Ensure paths with `generated`/`v2`/`models` but no `sdk/tests/` prefix are assigned to `@example/core`.

## Constraints / Guardrails
- Higher-priority conditions (a > b > c/d/e > f) must override lower ones.
- Do not assume `.py` files in `sdk/src/` paths map to `@example/sdk-tooling` unless condition b is met.
- Avoid using `@example/core` as a default for paths outside `sdk/` or without `generated`/`v2`/`models`.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) based on the priority hierarchy.

[reuse skill: priority-based-path-to-team-mapping | when: evaluating file path ownership | provides: team assignment logic]
