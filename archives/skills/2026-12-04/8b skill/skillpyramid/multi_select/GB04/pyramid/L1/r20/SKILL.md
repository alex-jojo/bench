---
name: multi-select-gb04-r20
description: |
  Gift Packing Skill (Provisional) with Conditional Logic Reuse
---

# Gift Packing Skill (Provisional)

## Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes known | provides: core conditional inclusion logic]

## Packing & Sealing Procedure
1. Pack `e` (Decorative ribbon) if `gift_wrap` is true (handled by higher-level packaging logic).  
2. Pack `d` (Tasting sample) if `gift_wrap` is true (handled by higher-level packaging logic).  
3. Pack `x` (Brand sticker) if `member` is true (handled by higher-level packaging logic).  
4. Pack `y` (Coaster) if `courier` is true (handled by higher-level packaging logic).  
5. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Cases
- **e (Decorative ribbon)**: Context-dependent logic managed externally.  
- **x (Brand sticker)** and **y (Coaster)**: No definitive rules in this skill.  
- **d (Tasting sample)**: No data to determine applicability.  

## Cited Observations
- Trajectory R20: `birthday` and `courier` true → included `c`, `f`, `a`, `b`.  
- Confirmed alignment with shared logic for core conditions.
