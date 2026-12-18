---
name: multi-select-gb04-r07
description: |
  Gift Box Packing Skill with base gift wrap requirements
---

## Gift Box Packing Skill

### Applicability Rules
[reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]

### Packing and Sealing Procedure
1. **Base Requirements (gift_wrap = true)**:  
   - Pack `a` (Tea)  
   - Pack `b` (Cookies)  
   - Pack `e` (Decorative ribbon)  

2. **Conditional Additions**:  
   - **c (Birthday card)**: Required when `birthday` is true.  
   - **x (Brand sticker)**: Required when `gift_wrap` is true.  
   - **y (Coaster)**: Required when `gift_wrap` is true.  
   - **f (Extra cushioning pad)**: Required when `courier` is true.  
   - **d (Tasting sample)**: Required when `first_order` is true.  
   - **b (Cookies)**: Required when `member` is true.  
   - **a (Tea)**: Required when `first_order` is true.  

3. **Sealing**:  
   - Seal the box only after confirming it contains exactly the required items (no extras, no omissions).  

### Verification
- Confirm the box contains:  
  - Base items: `a`, `b`, `e` (via gift-wrap-base-items)  
  - Conditional items: `c`, `x`, `y`, `f`, `d`, `b`, `a` (based on attributes)  
- Ensure no unneeded items are included.  

### Constraints / Guardrails
- Items are packed in full quantities as per the conditions.  
- No item removal is allowed.  
- Additional items (e.g., `c`, `d`, `f`, `x`, `y`) are included only when their conditions are met.  
- Overrides or conflicts with base requirements must be explicitly defined.  

### Output
- A sealed box containing:  
  - Base items: `a`, `b`, `e`  
  - Conditional items: `c`, `x`, `y`, `f`, `d`, `b`, `a` (as applicable)
