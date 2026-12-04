---
name: multi-select-gb04-r02
description: |
  Gift Box Packing with Birthday Card Reuse
---

# Gift Box Packing with Birthday Card Reuse

## Purpose
Pack a gift box with Tea (a) and Cookies (b) based on customer attributes, while delegating birthday card (c) inclusion to a shared atomic skill.

## When to Use
This skill applies when packing gift boxes for orders with:
- `first_order` false (Tea required)
- `member` true (Cookies required)
- Optional `birthday` attribute (triggers birthday card inclusion via reuse)

## Inputs / Expected Context
- Order slip with attributes: `first_order`, `member`, `birthday`, `courier`, `gift_wrap`
- Shelf inventory containing items a (Tea), b (Cookies), c (Birthday card)
- No evidence of requirements for d, e, x (tasting sample, ribbon, sticker)

## Workflow
1. **Pack Tea (a)** when `first_order` is false (observed in R02 with 1 point reward)
2. **Pack Cookies (b)** when `member` is true (observed in R02 with 1 point reward)
3. **Delegate birthday card (c) inclusion** via [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: conditional inclusion of item c]
4. **Exclude** f (Extra cushioning pad) and y (Coaster) unless `courier` or `gift_wrap` attributes are true respectively
5. **Do not pack** d, e, x (tasting sample, ribbon, coaster) due to no evidence of requirements in R02

## Verification
- Confirm box contains exactly one unit of a (Tea) when `first_order` is false
- Confirm box contains exactly one unit of b (Cookies) when `member` is true
- Confirm c (Birthday card) is present only when `birthday` is true (via reused skill)
- Confirm no units of f or y are present when `courier` and `gift_wrap` are false

## Constraints / Guardrails
- Only applies to orders where `first_order` is false and `member` is true
- Does not handle requirements for d, e, x (no evidence in R02)
- Excludes f and y unless their specific attributes (`courier`, `gift_wrap`) are true
- Birthday card inclusion is strictly delegated to the atomic skill

## Output
A gift box containing:
- 1 unit of a (Tea) if `first_order` is false
- 1 unit of b (Cookies) if `member` is true
- 1 unit of c (Birthday card) if `birthday` is true (via reuse)
- No units of f, y, d, e, x under current attribute conditions
