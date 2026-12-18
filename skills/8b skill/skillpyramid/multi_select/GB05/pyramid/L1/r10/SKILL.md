---
name: multi-select-gb05-r10
description: |
  Gift Box Packing Rules with Conditional Item Selection
---

### Gift Box Packing Rules with Conditional Item Selection

#### Applicability Conditions
- **a (Tea):** Required if `member` is true.  
- **b (Cookies):** Required if `courier` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **x (Brand sticker):** Required if `member` is true.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item inclusion]
2. **Explicitly include:**  
   - `c` (Birthday card) if `birthday` is true.  
   - `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Exclude unneeded items:**  
   - `d` (Tasting sample), `f` (Extra cushioning pad), `y` (Coaster) are never required.  
4. Seal only when the box contains exactly the required items (no extras).  

#### Verification
- Confirm all packed items match the order attributes' truth values.  
- Ensure no extras or omissions in the final box.  

#### Constraints / Guardrails
- Items are only included if their inclusion condition is explicitly met.  
- Must follow the exact item-attribute mappings defined in this skill.  

#### Output
- A box containing exactly one unit of every item required by the order attributes.  
- No unneeded items included.
