---
name: multi-select-gb02-r05
description: |
  Gift Packing Skill (Provisional) with shared base operation
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Always required (reused from shared skill).  
- **b (Cookies)**: Always required (reused from shared skill).  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Not required in this profile (birthday: false, gift_wrap: false).  
- **d (Tasting sample)**: Not required in this profile (no attributes triggering it).  
- **e (Decorative ribbon)**: Not required in this profile (gift_wrap: false).  
- **x (Brand sticker)**: Not required in this profile (no attributes triggering it).  
- **y (Coaster)**: Not required in this profile (no attributes triggering it).  

## Packing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: (no condition) | provides: a and b]  
2. If `courier` is true, pack `f` (Extra cushioning pad).  
3. Seal the box after adding exactly these items.  

## Unresolved Uncertainty
- The condition for `courier` triggering `f` is based on a single successful example (R05). Other attributes (e.g., `member`, `first_order`, `gift_wrap`) may influence other items, but no evidence is available to confirm or refute this.  
- Alternative explanations: Items `f` might also depend on combinations of attributes not observed in this profile.  

## Cited Evidence
- **Trajectory R05**: Successful packing of `a`, `b`, and `f` under `courier` = true, `gift_wrap` = false, and no birthday/first_order/member triggers.  
- **No conflicting data**: No failed attempts in this profile to rule out alternative conditions.
