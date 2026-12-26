---
name: co09-h06
description: |
  Identifies ownership for paths with `generated` directories after payments directory checks
---

# Generated Directory Ownership Check

## Purpose
Determines team ownership for paths containing `generated` directories when payments directory checks fail, mapping to `@example/sdk-tooling`.

## When to Use
- Paths with `generated` directories at any depth
- Only when payments directory checks (condition a) have already been evaluated and failed

## Inputs / Expected Context
- File path string to analyze
[reuse skill: payments-directory-check | when: path meets condition a | provides: payments team ownership]

## Workflow
1. Check if path meets condition a using payments-directory-check
2. If condition a is satisfied, return `@example/payments` immediately
3. If not, split the path into directory components
4. Check if any directory component is exactly `generated`
5. If true, return `@example/sdk-tooling`
6. If false, evaluate other conditions (b, d, e, f)

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments` via condition a
- Ensure paths like `sdk/src/generated/models/refund.py` return `@example/sdk-tooling`
- Validate paths without `generated` or `payments` directories follow other rules

## Constraints / Guardrails
- Condition a must be evaluated first using payments-directory-check
- Does not consider deeper directories like `v2` or `models` when condition a is satisfied
- Maintains original behavior for paths without `generated` directories

## Output
- `@example/payments` if condition a is met
- `@example/sdk-tooling` if `generated` directory is present
- Other conditions are evaluated only if both a and c are not met
