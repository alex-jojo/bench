---
name: multi-select-gb11-r01
description: |
  Skill: Gift Box Packing Policy with Conditional Item Inclusion
---

# Skill: Gift Box Packing Policy with Conditional Item Inclusion  
## Purpose
Implement conditional item inclusion based on order attributes using reusable logic.

## When to Use
- When applying gift box packing rules with conditional item dependencies
- When following specific attribute-to-item mappings for inclusion/exclusion

## Inputs / Expected Context
- Order attributes: `member`, `first_order`, `courier`, `gift_wrap`
- Shelf item IDs: `a`, `b`, `d`, `f`, `x`, `y`

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `member` is true | provides: pack `a` (Tea)]
2. [reuse skill: conditional-item-inclusion | when: `first_order` is false | provides: pack `b` (Cookies)]
3. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: pack `d` (Tasting sample)]
4. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is false | provides: pack `f` (Extra cushioning pad)]
5. Avoid packing `x` (Brand sticker) unless further evidence confirms its necessity under other conditions.
6. Seal the box only after confirming all required items are included and no extras are present.

## Applicability Rules  
- **a (Tea)**: Conditionally required based on `member` attribute.  
- **b (Cookies)**: Conditionally required based on `first_order` attribute.  
- **d (Tasting sample)**: Conditionally required based on `courier` attribute.  
- **f (Extra cushioning pad)**: Conditionally required based on `gift_wrap` attribute.  
- **x (Brand sticker)**: Untested possibility; not required in this case (`gift_wrap` false, `member` true).  
- **y (Coaster)**: Not required in this case (`gift_wrap` false).  

## Unresolved Uncertainty  
- **x (Brand sticker)**: The evidence does not rule out its inclusion under different order attributes (e.g., `member` true with `gift_wrap` true).  
- **y (Coaster)**: No data confirms or denies its inclusion conditions.  

## Cited Observations  
- **R01**: The final box included `x` (reward 0) and excluded `e` (decorative ribbon) and `y` (coaster), indicating `x` was unnecessary here.  
- **R01**: The task failed due to an incorrect final box, confirming that `x` was not required for this profile.
