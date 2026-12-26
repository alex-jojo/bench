---
name: multi-select-gb10-r06
description: |
  Provisional Gift-Packing Skill (Profile-24) with conditional item delegation
---

# Provisional Gift-Packing Skill (Profile-24)

## Purpose
Pack standard items a (Tea) and b (Cookies) while delegating conditional packing of c (Birthday card) and f (Extra cushioning pad) to a shared atomic skill.

## When to Use
- When order attributes include `gift_wrap: true` and `courier: true` (as observed in trajectory R06)
- When default gift items a and b are required for this profile

## Inputs / Expected Context
- Order attributes: `gift_wrap` (boolean), `courier` (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** as standard gift items for this profile.
2. [reuse skill: pack-birthday-card-and-cushioning | when: courier or birthday | provides: conditional packing of c and f]
3. Seal the box immediately after all items are added (including any from the reused skill).

## Verification
- Confirm presence of **a** and **b** in the box
- Confirm presence of **c** when `birthday: true` and **f** when `courier: true` via the reused skill
- Ensure no other items are packed

## Constraints / Guardrails
- Only applies to items a, b, c, and f
- Relies on the shared skill for conditional packing rules
- Cannot be used independently for full gift box packing without additional rules

## Output
- Exactly one unit of **a (Tea)** and **b (Cookies)**
- Exactly one unit of **c (Birthday card)** if `birthday: true`
- Exactly one unit of **f (Extra cushioning pad)** if `courier: true`
- No other items in the box
