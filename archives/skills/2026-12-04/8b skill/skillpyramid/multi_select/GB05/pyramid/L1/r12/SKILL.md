---
name: multi-select-gb05-r12
description: |
  Gift Packing Skill for Profile-03 (revised) with delegated attribute logic
---

# Gift Packing Skill for Profile-03 (revised)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: Trajectory R12 includes `c` in the sealed box when `birthday: true`.

## Packing Procedure
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `courier`, or `member` are true | provides: conditional item inclusion for `a`, `b`, `d`, `e`, `f`, `x`, `y`]  
2. Seal when the box contains exactly the required items (no extra units).  

## Verification
- Confirm items are packed exactly when their corresponding attributes are true.  
- Ensure no unneeded items are included.  

## Constraints / Guardrails
- Items are required based on at most two attributes.  
- `y` is never required for `gift_wrap` = false (confirmed in R01).  
- `f` is always required for `courier` = true (confirmed in R03).  
- Delegates item inclusion logic to `attribute-to-item-mapping` for consistency with profile-specific rules.
