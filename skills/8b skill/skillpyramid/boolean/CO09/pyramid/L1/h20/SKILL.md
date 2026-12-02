---
name: CO-co09-h20
description: |
  Determines team ownership using condition a (payments directory) as the primary check, delegating to payments-directory-check for atomic evaluation
---

# Team Ownership Determination with Payments Priority

## Purpose
Identifies team ownership by prioritizing condition a (payments directory) over other conditions like generated, models, or v2.

## When to Use
- Paths requiring team ownership determination with payments directory priority
- When condition a (sdk/src/payments/ or sdk/tests/payments/) is satisfied

## Inputs / Expected Context
- File path string to analyze
- Potential team ownership candidates (e.g., @example/quality, @example/sdk-tooling)

## Workflow
1. [reuse skill: payments-directory-check | when: path matches condition a | provides: payments team verification]
2. If condition a is satisfied, return `@example/payments` immediately
3. If condition a is not satisfied, evaluate other conditions in order:
   - Check if path starts with `sdk/tests/` (condition b)
   - Check for `generated` (condition c)
   - Check for `v2` (condition d)
   - Check for `models` (condition e)
   - Check if filename ends with `.py` (condition f)
4. Return the first matching team from remaining conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`
- Validate that non-payments paths fall back to other condition checks

## Constraints / Guardrails
- Condition a must be evaluated first using the atomic payments-directory-check skill
- Cannot override condition a with deeper directory components like `generated` or `models`
- Must maintain original priority order for other conditions when a is not met

## Output
- `@example/payments` if path matches condition a
- Team from other conditions if condition a is not satisfied
