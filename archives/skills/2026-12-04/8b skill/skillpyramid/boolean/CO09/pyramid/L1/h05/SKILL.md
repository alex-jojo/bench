---
name: co-co09-h05
description: |
  Determines team ownership by first checking payments directory condition (a), then evaluating v2 directory component
---

# Path Team Ownership Check

## Purpose
Identifies team ownership by prioritizing payments directory checks (condition a) before evaluating v2 directory components.

## When to Use
- Paths requiring team ownership determination
- When payments directory condition (a) needs priority over other conditions

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. Split the path into directory components
2. [reuse skill: payments-directory-check | when: path starts with payments directories | provides: payments team ownership]
3. If payments-directory-check returns a team, return that result
4. Else, check if any directory component is exactly `v2`
5. If found, return `@example/sdk-tooling`
6. Else, proceed to evaluate other conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` return `@example/sdk-tooling`
- Validate paths without payments directories or v2 components follow other rules

## Constraints / Guardrails
- Payments directory check must be evaluated before v2 condition
- Does not consider deeper directories like `generated` or `models` when payments condition is satisfied
- Only applies to paths not matching condition a

## Output
- `@example/payments` if path matches condition a
- `@example/sdk-tooling` if path contains `v2` directory component
- Other conditions are evaluated only if neither a nor v2 apply
