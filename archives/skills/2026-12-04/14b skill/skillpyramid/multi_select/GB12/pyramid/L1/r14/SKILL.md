---
name: multi-select-gb12-r14
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on observed conditions, delegating birthday card inclusion to the check-birthday-include-c skill.

## When to Use
When processing an order with known attributes (`birthday`, `gift_wrap`, etc.) and shelf access for items a-e.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`
- Shelf availability for items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon)

## Workflow
1. [reuse skill: check-birthday-include-c | when: birthday=true | provides: pack item c]
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true.
3. Pack items `a`, `b`, and `d` as observed in R14 (when `birthday`, `first_order`, and `gift_wrap` were all true), but verify against additional examples for confirmation.

## Verification
- Confirm item `c` is present **only when** `birthday` is true (via reuse of check-birthday-include-c).
- Ensure `e` is packed when `gift_wrap` is true.
- Validate that `a`, `b`, and `d` are packed under the same conditions as R14.

## Constraints / Guardrails
- Does not handle other items (`f`, `x`, `y`) unless explicitly validated.
- Reuse skill `check-birthday-include-c` must be used for `birthday`-dependent logic.
- Avoid assuming conditional requirements for `a`, `b`, or `d` without further evidence.

## Output
- A gift box containing:
  - `e` (Decorative ribbon) if `gift_wrap` is true
  - `c` (Birthday card) if `birthday` is true (via reuse)
  - `a`, `b`, and `d` under observed conditions (requires further validation)
