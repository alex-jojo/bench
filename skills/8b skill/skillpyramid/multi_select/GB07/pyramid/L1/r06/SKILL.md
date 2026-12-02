---
name: multi-select-gb07-r06
description: |
  Gift Box Packing Rules with Conditional Item Inclusion
---

### Gift Box Packing Rules with Conditional Item Inclusion

**Purpose**  
Packs items based on order attributes using reusable conditional logic for specific item-attribute pairs.

**When to Use**  
- When packing a gift box with conditional requirements for items c, e, and f.  
- When order attributes `birthday`, `gift_wrap`, and `courier` determine item inclusion.

**Inputs / Expected Context**  
- `birthday`: Boolean indicating if the order is for a birthday.  
- `gift_wrap`: Boolean indicating if gift wrapping is requested.  
- `courier`: Boolean indicating if courier delivery is selected.  

**Workflow**  
1. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: Pack item `c` (Birthday card)]  
2. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: Pack item `e` (Decorative ribbon)]  
3. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: Pack item `f` (Extra cushioning pad)]  
4. Seal the box only after confirming all required items are included (based on above rules).  

**Verification**  
- Confirm items `c`, `e`, and `f` are present in the box when their respective attributes are true.  
- Ensure no additional items are included unless explicitly required by other rules.  

**Constraints / Guardrails**  
- Only valid shelf items (`c`, `e`, `f`) can be packed via this skill.  
- Attributes must be one of the defined order attributes (`birthday`, `gift_wrap`, `courier`).  
- This skill does not handle items `a`, `d`, or `y`; their inclusion requires separate rules.  

**Output**  
- A sealed box containing items `c`, `e`, and `f` when their corresponding attributes are true.
