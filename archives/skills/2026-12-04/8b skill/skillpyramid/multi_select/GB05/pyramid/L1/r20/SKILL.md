---
name: multi-select-gb05-r20
description: |
  Gift Box Packing Skill (Provisional) with conditional item inclusion
---

```markdown
# Gift Box Packing Skill (Provisional) with Conditional Item Inclusion

## Applicability Rules
- **Reuses** core conditional logic from `attribute-to-item-mapping` for item inclusion decisions.
- **Applies** specific constraints for this profile: excludes `y` when `courier` is true, and prioritizes `d` when `first_order` and `courier` are both true.

## Packing Procedure
1. [reuse skill: attribute-to-item-mapping | when: `first_order` is true | provides: conditional item inclusion based on order attributes]
2. Apply profile-specific overrides:
   - Remove `y` if `courier` is true
   - Ensure `d` is included when both `first_order` and `courier` are true
3. Seal the box only after confirming all required items are included (no extras, no omissions).

## Unresolved Uncertainty
- **d**: Potential dependency on `gift_wrap` remains untested
- **f, x, y**: Relationships with `courier` and `first_order` require further validation

## Cited Evidence
- **R20**: Task succeeded with box `[a, b, d]` under `first_order: true`, `gift_wrap: false`, `courier: true`. Items `c, e, f, x, y` were excluded.
- **R03**: Confirmed `f` is required for `courier` = true
