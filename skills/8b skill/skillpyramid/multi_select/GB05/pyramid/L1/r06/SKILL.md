---
name: multi-select-gb05-r06
description: |
  Gift Box Packing Rules with Attribute-Driven Item Inclusion
---

### Skill: Gift Box Packing Rules  
**Applicability:**  
- Applies to gift box packing scenarios requiring conditional item inclusion based on order attributes.  

**Procedure:**  
1. [reuse skill: attribute-to-item-mapping | when: evaluating attribute-based item inclusion | provides: conditional item selection]  
2. Seal when the box contains exactly the required items.  

**Workflow:**  
1. **Evaluate Attributes:** Use the shared attribute-to-item-mapping logic to determine required items.  
2. **Pack Items:** Call `pack(item)` for each required item identified in step 1.  
3. **Seal Box:** Call `seal()` when all required items are included and no extras are present.  

**Verification:**  
- Confirm the box contains only items specified by the attribute-to-item-mapping skill.  
- Ensure no unneeded items are included.  

**Constraints / Guardrails:**  
- Only items defined in the shared skill may be packed.  
- No additional item checks or workflows are allowed beyond the shared logic.  

**Output:**  
A sealed box containing exactly the items required by the evaluated attributes, with no extras or omissions.
