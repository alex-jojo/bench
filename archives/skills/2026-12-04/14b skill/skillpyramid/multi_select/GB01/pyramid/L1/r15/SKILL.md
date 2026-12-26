---
name: multi-select-gb01-r15
description: |
  Skill: Gift Box Packing Policy (Profile-16) with core rules delegated
---

# Gift Box Packing Policy (Profile-16)

## Purpose
Pack gift boxes according to profile-specific rules while delegating core attribute-based inclusions to shared packing logic.

## When to Use
Used for gift box packing when order attributes include:
- `courier` (for extra cushioning)
- Unconfirmed status for `a`, `b`, `d` items
- No evidence for `c`, `e`, `x`, `y` items

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, `courier` attributes
- Shelf access to items `a`, `b`, `d`, `f`
- Delegation to [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c/e/f]

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: automatic inclusion of c/e/f]
2. Pack `f` (Extra cushioning pad) if `courier` is true (confirmed by R15's rewarded inclusion)
3. Avoid adding `a`, `b`, or `d` unless additional conditions (e.g., `first_order`, `member`, or `gift_wrap`) are confirmed to require them
4. Seal only when the box contains exactly the required items (e.g., `f` in this case) and no extraneous items

## Verification
- Confirm presence of item `f` when `courier` is true (via core-packing-rules verification)
- Confirm no unneeded items (`a`, `b`, `d`) are included unless explicitly required by other conditions
- Ensure core-packing-rules' constraints are respected (only handles c/e/f)

## Constraints / Guardrails
- Only handles items `f` and unconfirmed items `a`, `b`, `d`
- Delegates c/e/f handling to core-packing-rules
- Must not include items `c`, `e`, `x`, `y` unless explicitly required by other rules

## Output
- Exactly one unit of `f` (if `courier` is true)
- No unneeded items (`a`, `b`, `d`) unless explicitly required
- Proper delegation of c/e/f handling to core-packing-rules
