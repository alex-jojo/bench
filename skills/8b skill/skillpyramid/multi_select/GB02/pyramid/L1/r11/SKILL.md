---
name: multi-select-gb02-r11
description: |
  Gift-Packing Skill for Profile-15 with Conditional Item Inclusion
---

## Gift-Packing Skill for Profile-15

### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
- **d (Tasting sample)**: Required **if** `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap=True | provides: e (Decorative ribbon)]  
2. [reuse skill: conditional-item-inclusion | when: birthday=True | provides: c (Birthday card)]  
3. [reuse skill: conditional-item-inclusion | when: first_order=True or member=True | provides: a (Tea) and b (Cookies)]  
4. Pack **d** (Tasting sample) when `gift_wrap` is true.  
5. Seal the box **only** after confirming all required items are included (no extras).  

### Unresolved Uncertainty
- **f** (Extra cushioning pad) and **y** (Coaster) are excluded per conditional-item-inclusion constraints.  
- The policy’s fixed nature means this skill applies only to the observed profile (birthday=True, gift_wrap=True, etc.).  

### Cited Evidence
- **R11**: Sealed box contains `d`, `c`, `e` when `birthday=True`, `gift_wrap=True`.  
- **No contradictions**: No failed attempts in this trajectory conflict with the inclusion rules.
