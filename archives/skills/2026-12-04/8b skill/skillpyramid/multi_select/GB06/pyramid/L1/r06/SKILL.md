---
name: multi-select-gb06-r06
description: |
  Gift Packing Skill (Provisional)
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true (observed in R06).  
- **b (Cookies)**: Required when `gift_wrap` is true (observed in R06).  
- **c (Birthday card)**: Unresolved. No evidence in R06; may depend on `birthday` or `gift_wrap`.  
- **d (Tasting sample)**: Required when `birthday` is true (observed in R06).  
- **e (Decorative ribbon)**: [reuse skill: gift-wrap-decorative-ribbon | when: `gift_wrap` is present | provides: e inclusion logic]  
- **f (Extra cushioning pad)**: Required when `courier` is true (observed in R06).  
- **x (Brand sticker)**: Unresolved. No evidence in R06; may depend on `member` or `first_order`.  
- **y (Coaster)**: Unresolved. No evidence in R06; may depend on `courier` or `gift_wrap`.  

## Packing & Sealing Procedure
1. **Pack** items `b`, `a`, `e`, `f`, and `d` in any order if their respective conditions (`gift_wrap`, `first_order`, etc.) are met.  
2. **Seal** the box only after confirming all required items are included (no extra or missing units).  

## Unresolved Uncertainty
- **c (Birthday card)**: Could be required by `birthday` or `gift_wrap`, but no conflicting evidence in R06.  
- **x (Brand sticker)**: No clear attribute linkage in R06; may depend on untested rules.  
- **y (Coaster)**: No clear attribute linkage in R06; may depend on untested rules.  

## Evidence Cited
- **R06**: Successful box includes `b`, `a`, `e`, `f`, and `d` under `birthday=true`, `gift_wrap=true`, `first_order=true`, and `courier=true`. No failed attempts to compare.
