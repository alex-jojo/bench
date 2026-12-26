---
name: multi-select-gb09-r07
description: |
  Provisional Skill for Gift Box Packing (Instance: profile-12) with reuse for courier cushioning
---

# Provisional Skill for Gift Box Packing (Instance: profile-12)

## Purpose
Pack gift box items based on observed order attributes while reusing standardized courier cushioning logic.

## When to Use
When processing gift box packing tasks for profile-12 with potentially conflicting item inclusion rules.

## Inputs / Expected Context
- Order attributes (birthday, member, first_order, gift_wrap, courier)
- Shelf items a-f, x-y
- Historical task records (e.g., R07 failure)

## Workflow
1. Check order attributes for explicit item requirements (birthday, gift_wrap, first_order).
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier=true | provides: item f inclusion]
3. Avoid items with zero reward in successful attempts (e.g., y, d, e, x in R07).
4. Seal only when box contains exactly one unit of every required item (as determined by evidence) and no extras.

## Verification
- Confirm item f is present when courier=true via reuse skill
- Ensure item f is excluded when courier=false
- Validate no untested items (y, d, e, x) are included without evidence

## Constraints / Guardrails
- Only apply courier cushioning logic via reuse reference
- Do not assume item requirements beyond observed evidence
- Maintain single-trajectory constraints for unresolved conditions

## Output
- Gift box with verified required items and no extras
- Correct application of courier cushioning rule via reuse
