---
name: multi-select-gb06-r09
description: |
  Gift Box Packing Skill (Provisional)
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **d (Tasting sample)**: Required if `gift_wrap` is true.  
- **c (Birthday card)**: Not included in this case; may depend on `birthday` (untested).  
- **x (Brand sticker)**: Not included; no evidence for or against.  
- **y (Coaster)**: Not included; no evidence for or against.  

## Packing & Sealing Procedure
1. Pack `d` (Tasting sample) if `gift_wrap` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: executing e's packing | provides: packs e based on gift_wrap]  
3. Pack `f` (Extra cushioning pad) if `courier` is true.  
4. Pack `a` (Tea) and `b` (Cookies) if `first_order` is true.  
5. Seal when the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- **Birthday card (c)**: No evidence links it to `birthday` (true/false) in this case.  
- **Brand sticker (x)** and **Coaster (y)**: No observed inclusion or exclusion in this trajectory.  
- **Member status (member)**: No direct link to item inclusion in this case.  
- **First_order** and **member** interactions: Hypothesized but untested.  

## Evidence Cited
- **R09**: `gift_wrap` and `courier` attributes directly correlate with items `d`, `e`, and `f`.  
- **R09**: `first_order` and `member` attributes may influence inclusion of `a` and `b`, but no other trajectories are available for validation.
