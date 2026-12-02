---
name: multi-select-gb07-r04
description: |
  Skill: Gift Box Packing Rules (Provisional) with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules (Provisional)  
**Applicability:**  
- **Item `d` (Tasting sample):** Required when `member` is true and `gift_wrap` is false.  
- **Item `b` (Cookies):** Required when `member` is true and `gift_wrap` is false.  
- **Item `a` (Tea):** Required when `member` is true and `gift_wrap` is false.  
- **Item `c` (Birthday card):** Not required when `birthday` is false.  
- **Items `e`, `f`, `x`, `y`:** Potential dependencies on `gift_wrap`, `courier`, or `first_order` remain untested.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack `d` (Tasting sample)]  
2. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack `b` (Cookies)]  
3. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack `a` (Tea)]  
4. [reuse skill: conditional-item-inclusion | when: birthday is false | provides: pack `c` (Birthday card)]  
5. Seal the box only after confirming the exact required items (no extra units).  

**Unresolved Uncertainty:**  
- **Item `c`:** Could be required when `birthday` is true, but no positive example exists.  
- **Items `e`, `f`, `x`, `y`:** Potential dependencies on `gift_wrap`, `courier`, or `first_order` remain untested.  
- **Rule conflicts:** No evidence rules out alternative conditions (e.g., `d` might also depend on `courier`).  

**Citations:**  
- R04: `member` is true, `gift_wrap` is false, and the box contains `a`, `b`, `d` (no `c`, `e`, etc.).  
- No contradictory examples exist to invalidate current rules.  

**Note:** This skill is provisional and must be validated against additional trajectories.
