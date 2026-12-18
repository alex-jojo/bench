---
name: multi-select-gb04-r13
description: |
  Skill defining gift box packing rules with base gift wrap requirements
---

### Skill: Gift Box Packing Rules with Base Gift Wrap

**Purpose**  
Define gift box packing rules incorporating core gift wrapping requirements and task-specific conditions.

**When to Use**  
- When `gift_wrap` is true (triggers base gift wrap items)  
- When `first_order`, `birthday`, or `courier` attributes apply for additional items  

**Inputs / Expected Context**  
- `gift_wrap` (boolean)  
- `first_order` (boolean)  
- `birthday` (boolean)  
- `courier` (boolean)  
- `member` (boolean)  

**Workflow**  
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: a, b, e]  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Pack `x` (Brand sticker) if `courier` is true.  
4. Pack `a` (Tea) or `b` (Cookies) if `first_order` is true or `birthday` is true.  
5. Pack `d` (Tasting sample) if `courier` is true.  
6. Pack `y` (Coaster) if `courier` is true.  
7. Seal the box **only** if all required items are included and no unneeded items are present.  

**Verification**  
- Confirm base items `a`, `b`, and `e` are included via base skill.  
- Ensure additional items match conditions: `f`, `x`, `d`, `y` for `courier`; `a`/`b` for `first_order`/`birthday`.  
- Validate no unneeded items are present.  

**Constraints / Guardrails**  
- Base items are strictly enforced via reuse.  
- Additional items must follow explicit conditions.  
- No item removal or modification allowed.  

**Output**  
- Sealed box containing:  
  - Base items `a`, `b`, `e` (when `gift_wrap` is true)  
  - Conditional items `f`, `x`, `d`, `y`, `a`/`b` based on attributes
