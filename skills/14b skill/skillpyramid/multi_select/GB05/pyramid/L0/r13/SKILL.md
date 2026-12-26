---
name: multi-select-gb05-r13
description: |
  Gift-Packing Skill for Profile-12
---

### Gift-Packing Skill for Profile-12

#### Applicability Rules (Provisional)
- **a (Tea)**: Included when `gift_wrap` is true (observed in R13). Uncertain if `first_order` or other attributes are also required.
- **b (Cookies)**: Included when `gift_wrap` is true (R13). No evidence for exclusivity to `first_order`.
- **c (Birthday card)**: Not included when `birthday` is false (R13). Requires confirmation if `birthday` is the sole condition.
- **d (Tasting sample)**: Included when `gift_wrap` is true (R13). No evidence for other attribute dependencies.
- **e (Decorative ribbon)**: Included when `gift_wrap` is true (R13). Likely tied to gift-wrap execution.
- **f (Extra cushioning pad)**: Not included when `courier` is false (R13). Uncertain if `courier` is a required condition.
- **x (Brand sticker)**: Not included when `member` is false (R13). Requires confirmation if `member` is a condition.
- **y (Coaster)**: Not included in R13. No evidence for any condition; may be optional or context-dependent.

#### Packing and Sealing Procedure
1. Pack **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, and **e (Decorative ribbon)** when `gift_wrap` is true (R13).  
2. Exclude **c (Birthday card)** if `birthday` is false.  
3. Seal the box only when all required items are present (no overpacking/underpacking).  

#### Unresolved Uncertainty
- **a, b, d**: Could require `first_order` in addition to `gift_wrap` (R13 has both true). No other examples to confirm.  
- **f, x, y**: No observed inclusion in R13; need additional trajectories to test if `courier`, `member`, or other attributes trigger them.  
- **e**: May be strictly tied to `gift_wrap`, but untested in non-gift-wrap scenarios.  

#### Cited Evidence
- **R13**: Successful box includes a, b, d, e under `gift_wrap=true`, `first_order=true`. Excludes c, f, x, y under `birthday=false`, `courier=false`, `member=false`.  

> Note: This skill is provisional. Further examples are needed to confirm dependency rules (e.g., whether `first_order` or `member` affects item inclusion).
