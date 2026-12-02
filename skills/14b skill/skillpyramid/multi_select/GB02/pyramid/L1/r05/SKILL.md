---
name: multi-select-gb02-r05
description: |
  Provisional Skill for Gift Box Packing with Reused Decorative and Cushioning Items
---

# Provisional Skill for Gift Box Packing

#### Item Inclusion Rules (Based on R05, profile-16)
- **a (Tea)**: Included in this case, but no definitive condition established. May be part of a default selection or tied to unobserved attributes.
- **b (Cookies)**: Included here, but no clear rule derived. Could be a standard item or linked to untested attributes.
- **c (Birthday card)**: Not included (birthday: false). No evidence of inclusion when `birthday` is false.
- **d (Tasting sample)**: Not included. No observed condition linking it to this profile.
- **e (Decorative ribbon)**: Handled by [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap is true | provides: decorative ribbon e].
- **f (Extra cushioning pad)**: Handled by [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: courier is true | provides: cushioning pad f].
- **x (Brand sticker)**: Not included. No observed condition for inclusion.
- **y (Coaster)**: Not included. No evidence of requirement.

#### Packing Procedure
1. Use `pack(item)` for **a** and **b** (no explicit condition confirmed).
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are true | provides: e and/or f as needed].
3. Confirm no other items are added (e.g., **c**, **d**, **x**, **y** are excluded here).
4. Seal the box with `seal()` after all required items are added.

#### Uncertainties
- **a** and **b** may be part of a default selection or tied to unobserved attributes (e.g., `first_order`, `member`). Requires more data to confirm.
- **e** and **f** are now delegated to the shared skill, which handles their inclusion based on `gift_wrap` and `courier` attributes.

#### Cited Evidence
- Trajectory R05: `courier: true` → box contains **a**, **b**, **f**. No reward for sealing, but `task_success: true`.
- Reuse of [pack-decorative-ribbon-and-cushioning-pad] ensures **e** and **f** are included as needed without duplicating logic.
