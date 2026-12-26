---
name: co-quality-test-ownership
description: |
  Determines team ownership for paths starting with `sdk/tests/` after verifying they don't match the higher-priority `payments` directory condition.
---

# Quality Test Path Ownership Check

## Purpose
Identifies if a path starts with `sdk/tests/` and doesn't match the higher-priority `payments` directory condition, mapping to `@example/quality`.

## When to Use
- Paths beginning with `sdk/tests/` that do not match the `payments` directory condition
- After verifying the path doesn't meet condition a (`sdk/src/payments/` or `sdk/tests/payments/`)

## Inputs / Expected Context
- File path string to analyze
- [reuse skill: payments-directory-check | when: path analysis | provides: payments directory verification]

## Workflow
1. [reuse skill: payments-directory-check | when: path analysis | provides: payments directory verification]
2. If the result is `@example/payments`, skip to output
3. If the path begins with `sdk/tests/`, return `@example/quality`
4. If the path contains `generated`, `models`, or `v2` directories, evaluate those conditions
5. If the filename ends with `.py`, apply Python-specific rules

## Verification
- Confirm paths like `sdk/tests/orders/v1/generated/models/dispatch.test.ts` return `@example/quality`
- Ensure paths like `sdk/tests/payments/custom/test.py` return `@example/payments` due to condition a
- Validate paths like `sdk/tests/v2/models/test.py` correctly evaluate deeper conditions

## Constraints / Guardrails
- Must first verify the path doesn't meet condition a using payments-directory-check
- Cannot override the priority of condition a over condition b
- Maintains original handling of `generated`, `models`, and `v2` directories when condition a is not met

## Output
- `@example/quality` if path matches condition b and doesn't meet condition a
- Other team labels based on remaining conditions if applicable
