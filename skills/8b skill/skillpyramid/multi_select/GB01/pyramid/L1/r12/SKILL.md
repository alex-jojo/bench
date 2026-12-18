---
name: multi-select-gb01-r12
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

## Gift Packing Skill (Provisional)

### Applicability Rules (Based on R12)
- **Item c (Birthday card)**: Required when `birthday` is true.  
  *Observation*: In R12, `birthday` is true, and item `c` is included in the sealed box.  

- **Item d (Tasting sample)**: Required when `gift_wrap` is true.  
  *Observation*: In R12, `gift_wrap` is true, and item `d` is included.  

- **Item a (Tea) and b (Cookies)**: Required when `first_order` is true.  
  *Observation*: In R12, `first_order` is true, and both items are included.  

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: include c]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: include e]
3. Pack d if `gift_wrap` is true.
4. Pack a and b if `first_order` is true.
5. Seal the box after confirming all required items are included and no extras are present.

### Unresolved Uncertainty
- The dependency of `d` on `gift_wrap` could also involve `member` or `first_order`.  
- The inclusion of `a` and `b` might be tied to `member` status (true in R12) rather than `first_order`.  
- Items `f` may require additional attributes (e.g., `courier`) not observed in R12.
