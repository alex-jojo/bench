---
name: multi-select-gb04-r09
description: |
  Gift Box Packing Policy with base gift wrap requirements
---

### Skill: Gift Box Packing Policy with Base Requirements

#### Purpose  
Define gift box packing rules with a reusable base for gift wrapping requirements.

#### When to Use  
- When `gift_wrap` is true  
- When handling order-specific item requirements (e.g., `first_order`, `birthday`)  

#### Inputs / Expected Context  
- `gift_wrap` (boolean)  
- `birthday` (boolean)  
- `first_order` (boolean)  
- `member` (boolean)  
- `courier` (boolean)  

#### Workflow  
1. **Base Requirements (gift_wrap = true)**:  
   [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: a, b, e]  
   - This handles core gift wrapping items: `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon).  

2. **Additional Requirements**:  
   - If `first_order` is true:  
     - Include `b` (Cookies)  
   - If `birthday` is true:  
     - Include `c` (Birthday card)  
   - If `courier` is true:  
     - Include `f` (Extra cushioning pad)  
   - If `member` is true:  
     - Include `x` (Brand sticker)  

3. **Exclude Unnecessary Items**:  
   - Never include `d` (Tasting sample), `a` (Tea), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required.  

4. **Seal the Box**:  
   - Confirm all required items are included (no extras, no omissions).  

#### Verification  
- Confirm base items `a`, `b`, and `e` are included when `gift_wrap: true`.  
- Verify additional items match `first_order`, `birthday`, and `courier` conditions.  
- Ensure no unneeded items (e.g., `d`, `x`, `y`) are present.  

#### Constraints / Guardrails  
- Base items are managed by the referenced skill; no duplication allowed.  
- Additional items must align with explicit conditions.  
- No item removal is permitted.  

#### Output  
- A sealed box containing:  
  - `a` (Tea), `b` (Cookies), `e` (Decorative ribbon) when `gift_wrap: true`  
  - Additional items based on `first_order`, `birthday`, or `courier` attributes
