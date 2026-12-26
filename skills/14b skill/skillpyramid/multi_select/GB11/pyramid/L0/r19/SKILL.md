---
name: multi-select-gb11-r19
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Observed from R19)
- **Item `b` (Cookies)**: Always required when `gift_wrap` is true (as seen in this profile with `gift_wrap: true`).
- **Item `e` (Decorative ribbon)**: Always required when `gift_wrap` is true (observed here; likely tied to gift wrapping).
- **Item `a` (Tea)**: Required when `first_order` is true (this profile has `first_order: true`).
- **Item `d` (Tasting sample)**: Required when `first_order` is true (observed here; may be a first-time customer incentive).
- **Item `y` (Coaster)**: **Not required** in this profile (first pack attempt earned 0 reward, indicating incorrect inclusion).

#### Packing and Sealing Procedure
1. Pack items `b`, `a`, `d`, and `e` (based on observed rewards and task attributes).
2. **Do not pack** `y` (coaster) when `birthday` is false and `first_order` is true (as in this case).
3. Seal the box only when exactly these items are present (no extra copies, no missing required items).

#### Unresolved Uncertainty
- **Item `x` (Brand sticker)**: Not tested in this profile (no mention of membership or brand-specific rules).
- **Item `c` (Birthday card)**: Not included here (`birthday: false`), but no evidence rules out its inclusion if `birthday: true`.
- **Item `f` (Extra cushioning pad)**: Not tested in this profile (no indication of courier delivery or fragile items).

#### Key Observations from R19
- The failed seal included an unneeded `y` (coaster), which earned 0 reward.
- Correct items (`a`, `b`, `d`, `e`) were rewarded, but the task failed, suggesting either:
  - An untested missing item (e.g., `x` or `f`).
  - An over-packing error (though no extra copies were present).
- The policy does **not** require packing order to match attribute logic (e.g., `member: true` did not trigger `x` here).

#### Constraints from This Episode
- **Confirmed exclusion**: `y` is not required when `birthday: false` and `first_order: true`.
- **Untested possibilities**: Role of `member: true` (no `x` packed), `courier: false` (no `f` packed).
