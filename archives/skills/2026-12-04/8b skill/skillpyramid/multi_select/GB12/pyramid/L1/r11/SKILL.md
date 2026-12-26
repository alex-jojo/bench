---
name: multi-select-gb12-r11
description: |
  Gift Box Packing Rules for Profile R11 with Conditional Logic Reuse
---

### Skill: Gift Box Packing Rules for Profile R11 with Conditional Logic Reuse

#### Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-order-attributes | when: gift_wrap, member, first_order, or birthday is true | provides: item inclusion logic based on order attributes]

- **y (Coaster):** Explicitly excluded unless required by other attributes (unresolved).  
  *Evidence:* Trajectory R11 (step 2) packs `y` but earns 0 reward, indicating it is unneeded here.  

#### Packing and Sealing Procedure
1. **Invoke** the `conditional-item-inclusion-based-on-order-attributes` skill to determine required items based on active attributes.  
2. **Pack** items as specified by the invoked skill.  
3. **Avoid** packing `y` (Coaster) unless explicitly required by other attributes (unresolved).  
4. **Seal** the box only after confirming all required items are included.  

#### Unresolved Uncertainty
- **Item `c` (Birthday card):** While `birthday` = true in this case, the failure to include `c` in R11 suggests it may be a conditional requirement, but the policy’s exact logic remains unclear.  

#### Cited Observations
- **R11 (step 2):** Packing `y` earns 0 reward, indicating it is unneeded in this profile.  
- **R11 (steps 1–6):** Missing `c` despite `birthday` = true, leading to `task_success` false.
