---
name: multi-select-gb02-r02
description: |
  Provisional Gift-Packing Skill with Reused Decorative Elements
---

# Provisional Gift-Packing Skill

## Purpose
Pack items based on R02 profile rules, reusing atomic decorative element handling

## When to Use
- When processing orders with first_order: true and birthday: true
- When gift_wrap and courier attributes are defined

## Inputs / Expected Context
- Current order slip with gift_wrap, courier, first_order, and birthday attributes
- Access to shelf items a (Tea), b (Cookies), e (Decorative ribbon), f (Cushioning pad)

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes are set | provides: decorative ribbon (e) and cushioning pad (f)]
2. Pack `a` (Tea) and `b` (Cookies) if applicable to this profile
3. Seal the box when all required items are included

## Verification
- Confirm decorative ribbon (e) is present when gift_wrap is true
- Confirm cushioning pad (f) is present when courier is true
- Verify Tea (a) and Cookies (b) are included per profile rules
- Ensure no unneeded items are included

## Constraints / Guardrails
- Only applies to items a, b, e, f
- Does not handle other packing rules or attributes
- Must be used as a component of broader packing policies

## Output
- Exactly one unit of e if gift_wrap is true
- Exactly one unit of f if courier is true
- One unit each of a (Tea) and b (Cookies) when applicable
- No other items in the box
