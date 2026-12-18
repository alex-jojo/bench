---
name: gift-wrap-base-items
description: |
  Skill defining core gift wrapping item requirements based on gift_wrap attribute
---

### Skill: Gift Wrapping Base Item Requirements

**Purpose**  
Define the core items required for gift wrapping when the `gift_wrap` attribute is true.

**When to Use**  
- When `gift_wrap` is true  
- No other conditions are required for this base skill  

**Inputs / Expected Context**  
- `gift_wrap` (boolean)  

**Workflow**  
1. **Base Requirement (gift_wrap = true)**:  
   - Pack `a` (Tea)  
   - Pack `b` (Cookies)  
   - Pack `e` (Decorative ribbon)  

2. **Sealing**:  
   - Seal the box only after confirming all required items are included (no extras, no omissions).  

**Verification**  
- Confirm the box contains exactly the required items: `a`, `b`, and `e`.  
- Ensure no unneeded items are included.  

**Constraints / Guardrails**  
- Items are packed in full quantities as per the conditions.  
- No item removal is allowed.  
- Additional items (e.g., `c`, `d`, `f`, `x`, `y`) are not included unless explicitly defined in other rules.  

**Output**  
- A sealed box containing:  
  - `a` (Tea)  
  - `b` (Cookies)  
  - `e` (Decorative ribbon)

[reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]
