---
name: co-co01-h06
description: |
  Assigns test paths to quality team with payments-specific ownership delegation
---

# CO-co01-h06: Test Ownership Mapping

## Purpose
Assigns file paths starting with `sdk/tests/` to the `@example/quality` team, delegating payments-specific ownership checks to a shared skill.

## When to Use
- Paths starting with `sdk/tests/` (condition b)
- Paths that may contain `payments` subdirectories (condition a)

## Inputs / Expected Context
- File path string
- No filename extensions (f) or other directory conditions (c/d/e) should override this rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/tests/payments/ | provides: payments team mapping]
2. If step 1 returns a team, use it
3. If no team was returned, check if path starts with `sdk/tests/`
4. If true, return `@example/quality`
5. If false, defer to other conditions

## Verification
- Confirm paths like `sdk/tests/payments/unit_tests/test.py` return `@example/payments`
- Ensure paths like `sdk/tests/other_dir/file.py` return `@example/quality`
- Validate paths like `sdk/tests/models/file.py` (without payments) still default to quality

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`
- Explicitly overrides conditions c/d/e for paths with `payments` subdirectories
- Does not apply to paths starting with `sdk/src/` or `sdk/tests/payments/` (handled by shared logic)

## Output
- `@example/payments` for paths matching `sdk/tests/payments/`
- `@example/quality` for other `sdk/tests/` paths
- Delegates to other rules for paths not matching condition b
