---
name: multi-select-gb04-r04
description: |
  Gift Box Packing Skill (Provisional) with birthday card logic delegated
---

# Gift Box Packing Skill (Provisional)

## Purpose
Pack gift boxes according to R04 rules while delegating birthday card inclusion to a shared atomic skill.

## When to Use
This skill is used when processing gift box orders with the following attributes:
- `gift_wrap` (true/false)
- `courier` (true/false)
- `birthday` (true/false)

## Inputs / Expected Context
- Order attributes including `gift_wrap`, `courier`, and `birthday`
- Shelf inventory with items a-f, x, y available
- 12 action calls remaining (including seal)

## Workflow
1. Use `pack(item)` for required items based on the following conditions:
   - Item `b` (Cookies) when `gift_wrap` is true
   - Item `a` (Tea) when `gift_wrap` is true
   - Item `f` (Extra cushioning pad) when `courier` is true
2. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c if needed]
3. Seal the box with `seal()` only when all required items are included (no extras)
4. Reserve one call for sealing; avoid premature sealing

## Verification
- Confirm that the gift box contains:
  - Exactly one unit of item `c` when `birthday` is true
  - No units of item `c` when `birthday` is false
  - Items `a`, `b`, and `f` according to their respective conditions
  - No unneeded items from d, e, x, or y

## Constraints / Guardrails
- Only applicable when `birthday`, `gift_wrap`, and `courier` attributes are explicitly true or false
- Does not handle other item inclusion rules beyond those specified
- Must not include untested items (d, e, x, y) unless explicitly required

## Output
- A gift box containing:
  - Items `a`, `b`, and `f` based on attribute conditions
  - Item `c` if `birthday` is true
  - No other items from d, e, x, or y
  - Exactly one call to `seal()` when all required items are included
