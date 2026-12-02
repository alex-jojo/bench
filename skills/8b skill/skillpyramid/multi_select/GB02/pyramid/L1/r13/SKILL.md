---
name: multi-select-gb02-r13
description: |
  Gift Box Packing Skill (Provisional) with base operation reuse
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **Item `c` (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: In R13, `birthday` was false, and `c` was packed but received 0 reward (unneeded).  
  *Ruled out*: `c` is not required when `birthday` is false.  

- **Item `d` (Tasting sample)**: Required **if** `courier` is true.  
  *Evidence*: In R13, `courier` was true, and `d` was packed with 1 reward.  
  *Unresolved*: Could also depend on `gift_wrap` (false in R13).  

- **Item `f` (Extra cushioning pad)**: Required **if** `first_order` is true.  
  *Evidence*: In R13, `first_order` was true, and `f` was packed with 1 reward.  
  *Unresolved*: Could also depend on `member` (true in R13).  

- **Items `e` (Decorative ribbon) and `x` (Brand sticker)**: No tested conditions.  
  *Unresolved*: May depend on unobserved attributes or combinations.  

## Packing & Sealing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: unconditional | provides: a (Tea), b (Cookies)]
2. Pack `d` (Tasting sample) if `courier` is true.  
3. Pack `f` (Extra cushioning pad) if `first_order` is true.  
4. Pack `c` (Birthday card) **only if** `birthday` is true.  
5. Seal the box **only** when all required items are included and no extras are present.  

## Unresolved Uncertainties
- `d` could depend on `gift_wrap` (untested).  
- `e` and `x` require further examples to determine conditions.  

## Cited Evidence
- **R13**: `birthday=false`, `member=true`, `first_order=true`, `courier=true`. Final box included `b`, `c`, `a`, `d`, `f` but failed. `c` was unneeded (0 reward), while others were rewarded.
