---
name: multi-select-gb11-r03
description: |
  Gift Box Packing Skill (Profile-27) with conditional item inclusion
---

## Gift Box Packing Skill (Profile-27) with Conditional Item Inclusion

### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
- **y (Coaster)**: Required **if** `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Never required.  

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: birthday card inclusion]  
2. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: ribbon and coaster inclusion]  
3. Exclude items `f` and `x` as they are never required.  
4. Seal when the box contains exactly the required items (no extras).  

### Unresolved Uncertainty
- **Items `d`, `a`, and `b`**: Removed from inclusion logic as they lack clear attribute linkage in this skill. Their inclusion in prior attempts may reflect synthetic script artifacts.  
- **Excluded items `f` and `x`**: Explicitly excluded based on historical exclusion in R03.  

### Cited Evidence
- **R03**: Task failed with overpacked items `d`, `e`, `a`, `b`, `y`, `c`. Conditional inclusion of `c`, `e`, and `y` aligns with `birthday` and `gift_wrap` attributes, while `d`, `a`, and `b` lack defined rules. Excluded items `f` and `x` were omitted in prior attempts.
