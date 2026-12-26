---
name: multi-select-gb05-r07
description: |
  Provisional Skill for Gift Box Packing
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Observed Conditions)
- **Item `c` (Birthday card)** is included **when `birthday` is true** (as in R07, where `birthday: true` and `c` is present).
- **Item `e` (Decorative ribbon)** is included **when `birthday` is true** (observed in R07, though `gift_wrap` is false here, so not tied to gift wrapping).
- **Items `a` (Tea)** and **`b` (Cookies)** are included in this profile but their inclusion conditions are **untested** (no other trajectories to confirm dependency on attributes like `first_order`, `member`, or `courier`).
- **Items `d`, `f`, `x`, `y`** are **not** included in this profile, but their exclusion is **not confirmed** as a rule (no evidence rules them out).

#### Packing Procedure
1. Pack `b` (Cookies), `a` (Tea), `c` (Birthday card), and `e` (Decorative ribbon) **if `birthday` is true**.
2. Seal the box once all required items are packed (no extra copies or missing items).

#### Unresolved Uncertainty
- **Untested possibilities**: Whether `a`, `b`, or other items depend on attributes like `first_order`, `member`, or `courier` (no other trajectories to confirm).
- **No evidence** ties `e` to `gift_wrap` (it is included in R07 despite `gift_wrap: false`).

#### Cited Evidence
- **R07**: Task success with `birthday: true` and box contents `[a, b, c, e]`.
