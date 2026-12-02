---
name: multi-select-gb02-r02
description: |
  Gift Box Packing Skill (Profile-29) with shared tea/cookies base
---

# Gift Box Packing Skill (Profile-29)

## Applicability Rules
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required if `courier` is true.  
- **c (Birthday card)**: Untested possibility; may be required if `birthday` is true.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing & Sealing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: a, b]  
2. Pack `e` if `gift_wrap` is true.  
3. Pack `f` if `courier` is true.  
4. Seal the box after confirming all required items are included.  

## Unresolved Uncertainty
- **Birthday card (c)**: No evidence confirms or rules out its inclusion when `birthday` is true.  
- **Tea (a) and Cookies (b)**: Their inclusion is now unconditionally guaranteed by the shared skill.  
- **Other items (x, y)**: Absence in R02 does not definitively rule out their use in other profiles.  

## Cited Evidence
- **R02**: Successful box contains `e`, `b`, `a`, `f` under `gift_wrap=true`, `first_order=true`, `courier=true`.  
- **No failed attempts** provided for constraint comparison.
