---
name: multi-select-gb11-r08
description: |
  Skill: Gift Box Packing for Order Attributes with Conditional Inclusion
---

### Skill: Gift Box Packing for Order Attributes

#### Applicability Rules
- **Item d (Tasting sample)**: Required when `first_order` is true.  
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **Item c (Birthday card)**: Excluded when `birthday` is false.  
- **Item a (Tea)** and **Item b (Cookies)**: Included when `gift_wrap` is true (based on observed trajectory R08).  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack d]  
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]  
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack a]  
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack b]  
5. **Seal** only after confirming the box contains exactly one unit of each required item.  

#### Verification
- Confirm the box contains `d` when `first_order` is true.  
- Confirm the box contains `e`, `a`, and `b` when `gift_wrap` is true.  
- Ensure `c` is excluded when `birthday` is false.  

#### Constraints / Guardrails
- Only applies to items with explicitly defined attribute dependencies.  
- Assumes `a` and `b` are conditionally included when `gift_wrap` is true (based on trajectory R08).  
- Must be paired with attribute-specific rules for complete packing logic.
