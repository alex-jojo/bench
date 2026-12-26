---
name: multi-select-gb01-r03
description: |
  Gift-Packing Skill for Profile-02 with core delegation
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack member-exclusive items (a, b) and delegate birthday/gift-wrap/courier item rules to core logic.

## When to Use
Used for profile-02 gift-packing when:
- `member` is true (triggers a/b packing)
- Order attributes `birthday`, `gift_wrap`, or `courier` are true (triggers core item rules)

## Inputs / Expected Context
- Order slip with `member`, `birthday`, `gift_wrap`, `courier` attributes
- Shelf access to a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)
- Delegation to [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes true | provides: automatic c/e/f packing]

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes true | provides: automatic c/e/f packing]
2. Pack **a (Tea)** and **b (Cookies)** if `member` is true
3. Seal the box only when it contains exactly one unit of **a** and **b** (plus any core-rule items c/e/f when applicable)

## Verification
- Confirm presence of item c when `birthday` is true (via core rules)
- Confirm presence of item e when `gift_wrap` is true (via core rules)
- Confirm presence of item f when `courier` is true (via core rules)
- Confirm presence of item a and b when `member` is true
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Only handles items a, b, c, e, f
- Core rules must be used for c/e/f logic
- Does not modify or validate other items
- Must be used as a delegate skill in combination with profile-specific rules

## Output
Exactly one unit each of required items a, b (when member=true) and c/e/f (when applicable via core rules) added to the gift box
