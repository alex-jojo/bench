---
name: multi-select-gb01-r04
description: |
  Skill: Gift Box Packing for Profile-11 with core rule delegation
---

# Gift Box Packing for Profile-11

## Purpose
Pack profile-specific items (a, b) while delegating standard attribute-driven inclusions (c, e, f) to core packing rules.

## When to Use
Used for gift box assembly when:
- Order slip indicates Profile-11 requirements
- `birthday`, `gift_wrap`, or `courier` attributes are present

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)
- Access to core-packing-rules skill

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes present | provides: automatic inclusion of c, e, f]
2. Pack `a` (Tea) and `b` (Cookies) if observed in successful examples (R04 shows them, but task failure implies further validation is needed)

## Verification
- Confirm presence of item c when `birthday` is true
- Confirm presence of item e when `gift_wrap` is true
- Confirm presence of item f when `courier` is true
- Confirm presence of items a and b in successful examples (R04)
- Ensure no extra copies of these items are added

## Constraints / Guardrails
- Only handles items a, b, c, e, f
- Core-packing-rules must be executed first to ensure standard inclusions
- Does not modify or validate other items
- Must be used as a delegate skill in combination with profile-specific rules

## Output
Gift box containing:
- Exactly one unit of c (if birthday=true)
- Exactly one unit of e (if gift_wrap=true)
- Exactly one unit of f (if courier=true)
- Items a and b as per successful examples (R04)
