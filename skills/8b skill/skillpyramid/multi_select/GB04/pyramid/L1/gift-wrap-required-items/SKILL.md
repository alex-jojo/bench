---
name: gift-wrap-required-items
description: |
  Skill defining core gift wrapping item requirements based on the `gift_wrap` attribute, with additional conditions for `birthday` and `first_order`
---

### Skill: Gift Wrapping Item Requirements

**Purpose**  
Define the core items required for gift wrapping based on the `gift_wrap` attribute, with additional conditions for `birthday` and `first_order`.

**When to Use**  
- When `gift_wrap` is true  
- When `birthday` is true (for additional items)  
- When `first_order` is true (for additional items)

**Inputs / Expected Context**  
- `gift_wrap` (boolean)  
- `birthday` (boolean)  
- `first_order` (boolean)  

**Workflow**  
1. **Base Requirement (gift_wrap = true)**:  
   [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base items]  

2. **Birthday Condition (birthday = true)**:  
   - Pack `c` (Birthday card)  

3. **First Order Condition (first_order = true)**:  
   - Pack `a` (Tea)  
   - Pack `b` (Cookies)  

4. **Sealing**:  
   - Seal the box only after confirming all required items are included (no extras, no omissions).  

**Verification**  
- Confirm the box contains exactly the required items based on the active conditions.  
- Ensure no unneeded items are included.  

**Constraints / Guardrails**  
- Items are packed in full quantities as per the conditions.  
- No item removal is allowed.  
- Additional items (e.g., `f`, `d`, `x`, `y`) are not included unless explicitly defined in other rules.  

**Output**  
- A sealed box containing:  
  - `a`, `b`, `e` (always when `gift_wrap` is true)  
  - `c` (when `birthday` is true)  
  - `a`, `b` (when `first_order` is true)
