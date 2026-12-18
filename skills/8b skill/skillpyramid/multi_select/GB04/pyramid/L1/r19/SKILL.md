---
name: multi-select-gb04-r19
description: |
  Gift Box Packing Rules with Base Gift Wrap Requirements
---

### Skill: Gift Box Packing Rules with Base Gift Wrap Requirements

**Purpose**  
Define gift box packing rules incorporating base gift wrap requirements and task-specific conditions.

**When to Use**  
- When `gift_wrap` is true  
- When `first_order` is true for additional items  
- When `birthday`, `member`, or `courier` attributes apply  

**Inputs / Expected Context**  
- `gift_wrap` (boolean)  
- `first_order` (boolean)  
- `birthday` (boolean)  
- `member` (boolean)  
- `courier` (boolean)  

**Workflow**  
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]  
2. **Add Tasting Sample (d)** if `first_order` is true:  
   - Pack `d` (Tasting sample) when `first_order`: true  
3. **Avoid Brand Sticker (x)**:  
   - Do not pack `x` unless explicitly required by other attributes (untested)  
4. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

**Verification**  
- Confirm the box contains:  
  - `a` (Tea), `b` (Cookies), `e` (Decorative ribbon) from base requirements  
  - `d` (Tasting sample) if `first_order`: true  
- Ensure no unneeded items (e.g., `x`) are included  

**Constraints / Guardrails**  
- Base items (`a`, `b`, `e`) are handled by the reused skill  
- Additional items depend on untested conditions (`first_order`, `birthday`, etc.)  
- No item removal is allowed  

**Output**  
- A sealed box containing:  
  - `a` (Tea), `b` (Cookies), `e` (Decorative ribbon)  
  - `d` (Tasting sample) if `first_order`: true
