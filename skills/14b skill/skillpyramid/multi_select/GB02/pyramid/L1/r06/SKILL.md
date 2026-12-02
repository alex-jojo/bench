---
name: multi-select-gb02-r06
description: |
  Skill: Gift Box Packing Policy (Provisional) with shared ribbon/cushioning logic
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack tea (a), cookies (b), and extra cushioning pad (f) for courier delivery while delegating ribbon/e handling to shared logic

## When to Use
- When courier delivery is true (requires a, b, f)
- When gift_wrap is true (requires e via shared logic)

## Inputs / Expected Context
- Current order slip with gift_wrap and courier attributes
- Access to shelf items a, b, f, and shared logic for e

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier | provides: ribbon/cushioning handling]
2. If courier is true, pack one unit of a (Tea) and b (Cookies)
3. Do not pack x (Brand sticker) in this profile (member: true, courier: true)
4. Seal the box only when it contains exactly one unit of a, b, f and no other items

## Verification
- Confirm that a and b are present when courier is true
- Confirm that f is present when courier is true
- Ensure no other items are included
- Verify shared logic correctly handles e when gift_wrap is true

## Constraints / Guardrails
- Only applies to items a, b, f and shared e logic
- Does not handle other packing rules or attributes
- Must be used as a component of broader packing policies

## Output
- Exactly one unit of a and b if courier is true
- Exactly one unit of f if courier is true
- Exactly one unit of e if gift_wrap is true (via shared logic)
- No other items in the box
