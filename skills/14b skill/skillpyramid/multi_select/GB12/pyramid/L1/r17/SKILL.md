---
name: multi-select-gb12-r17
description: |
  Gift-Packing Skill for Profile-11 with delegated inclusion logic
---

# Gift-Packing Skill for Profile-11

## Purpose
Delegate attribute-based item inclusion and sealing validation to a shared atomic skill while preserving contextual constraints

## When to Use
When packing gift boxes for Profile-11 customers with known attribute combinations (birthday, gift_wrap, etc.)

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `member`, `first_order`, `courier`)
- Shelf items with known inclusion rules
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute-based inclusion required | provides: item inclusion and sealing validation]
2. Confirm that the shared skill handles:
   - `c` (Birthday card) when `birthday` is true
   - `e` (Decorative ribbon) when `gift_wrap` is true
   - `a` (Tea) and `b` (Cookies) when `first_order` is true
   - `d` (Tasting sample) when `first_order` and `courier` are both true
3. Maintain original contextual awareness for Profile-11-specific edge cases not covered by the shared skill

## Verification
- Confirm shared skill correctly implements attribute-based inclusion rules
- Validate sealing occurs only when all required items are present
- Ensure no unneeded items are included in the box

## Constraints / Guardrails
- Only use shared skill for attribute-based inclusion logic
- Do not assume additional rules beyond what the shared skill provides
- Maintain awareness of Profile-11-specific context that may affect item inclusion

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items, with Profile-11-specific context preserved
