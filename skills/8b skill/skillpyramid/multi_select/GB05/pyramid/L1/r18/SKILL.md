---
name: gift-packing-rules-profile-24
description: |
  Skill for packing gifts based on attribute-driven item inclusion using a shared mapping
---

### Skill: Gift Packing Rules for Profile-24

**Applicability Rules:**  
- **Item inclusion:** Determined via [reuse skill: attribute-to-item-mapping | when: attribute evaluation | provides: conditional item selection]  
- **Sealing:** Only occurs after full attribute evaluation and item inclusion.

**Procedure:**  
1. Evaluate order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`.  
2. [reuse skill: attribute-to-item-mapping | when: attribute evaluation | provides: conditional item selection]  
3. Seal the box only after confirming all required items are included (no extra items).  

**Verification:**  
- Confirm items are packed exactly when their corresponding attributes are true.  
- Ensure no unneeded items are included.  

**Constraints / Guardrails:**  
- Items are required based on at most two attributes.  

**Output:**  
A list of items packed based on the evaluated attributes, with no extras or omissions.
