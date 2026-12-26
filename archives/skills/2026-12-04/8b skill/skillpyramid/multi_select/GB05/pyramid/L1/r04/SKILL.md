---
name: multi-select-gb05-r04
description: |
  Skill for gift box packing when birthday is true, reusing attribute-to-item-mapping logic
---

### Skill: Birthday-Driven Gift Box Packing

#### Applicability Rules
- **Trigger**: Use this skill **only when** `birthday` is true.  
  *Evidence*: In trajectory R04, `birthday` was true, and the sealed box included item `c` (Birthday card). No conflicting examples exist.  

#### Packing and Sealing Procedure
1. **Check `birthday`**: If true, **reuse** the `attribute-to-item-mapping` skill to determine required items.  
   ```text
   [reuse skill: attribute-to-item-mapping | when: birthday is true | provides: attribute-driven item inclusion]
   ```
2. **Seal** the box only when it contains exactly the required items (no extra units or missing items).  

#### Verification
- Confirm items are packed exactly when their corresponding attributes are true.  
- Ensure no unneeded items are included.  

#### Constraints / Guardrails
- This skill **only applies when `birthday` is true**. Other attributes (e.g., `gift_wrap`, `first_order`) are handled by the referenced skill.  
- `y` is never required for `gift_wrap` = false (confirmed in R01).  
- `f` is always required for `courier` = true (confirmed in R03).  

#### Output
A list of items packed based on the evaluated attributes, with no extras or omissions, specifically triggered by `birthday` = true.
