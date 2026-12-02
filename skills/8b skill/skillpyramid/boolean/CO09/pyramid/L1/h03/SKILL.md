---
name: co-co09-h03
description: |
  Assigns paths starting with `sdk/tests/` to `@example/quality` while delegating condition a checks to a shared skill.
---

# Quality Team Ownership Check for Test Paths

## Purpose
Identifies if a path starts with `sdk/tests/` (condition b), which consistently maps to `@example/quality`. For non-test paths, delegates to a shared skill for condition a evaluation.

## When to Use
- Paths beginning with `sdk/tests/`
- Non-test paths requiring condition a evaluation

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. Check if the path starts with `sdk/tests/` (condition b)
2. If true, return `@example/quality` as the owning team
3. [reuse skill: payments-directory-check | when: path does not start with sdk/tests/ | provides: check condition a]
4. If condition a is met through the delegated check, return `@example/payments`
5. Otherwise, evaluate remaining conditions (c/d/e, f)

## Verification
- Confirm paths like `sdk/tests/unit_test.py` return `@example/quality`
- Ensure paths like `sdk/src/payments/v2/models/refund.py` correctly delegate to payments-directory-check

## Constraints / Guardrails
- Condition b must be evaluated before any other conditions
- Delegates condition a evaluation to a shared skill for consistency
- Maintains priority order of conditions as defined in the benchmark task

## Output
- `@example/quality` if path matches condition b
- `@example/payments` if condition a is met through delegation
- Other conditions are evaluated only if neither condition a nor b is met
