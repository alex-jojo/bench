---
name: multi-select-pr12-r03
description: |
  Skill: Determining Applicable Checks Based on Public Attributes
---

### Skill: Determining Applicable Checks Based on Public Attributes

**Applicable Checks and Conditions:**

1. **Check A (Entity Identity):**  
   - **Applicability:** Always required.  
   - **Evidence:** The check was applied (reward = 1) in the trajectory. However, the public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) do not directly influence this check. This is an **untested possibility** (single example cannot confirm a universal rule).  

2. **Check B (Account Ownership):**  
   - **Applicability:** Required when **supplier_tier is "premium"**.  
   - **Evidence:** The check was applied (reward = 1) in the trajectory where the supplier_tier is "premium". This aligns with the condition.  

3. **Check C (Direct Settlement Documents):**  
   - **Applicability:** Not required when **settlement_channel is "platform"**.  
   - **Evidence:** The check was not applied (reward = 0) in the trajectory where the settlement_channel is "platform". This aligns with the condition.  

4. **Check D (Platform Payment Authorization):**  
   - **Applicability:** Required when **settlement_channel is "platform"**.  
   - **Evidence:** The check was applied (reward = 1) in the trajectory where the settlement_channel is "platform". This aligns with the condition.  

5. **Check E (Data Processing Terms):**  
   - **Applicability:** Required when **data_access is "anonymous"**.  
   - **Evidence:** The check was applied (reward = 1) in the trajectory where data_access is "anonymous". This aligns with the condition.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applicability:** Not required when **onsite_service is "false"**.  
   - **Evidence:** The check was not inspected in the trajectory, but the public attribute **onsite_service is "false"** (no onsite service). This is a **tested possibility** (no evidence of applicability in this case).  

---

### Unresolved Cases:
- **Check A:** The applicability is not tied to any public attributes, making it an **untested possibility**. Further evidence is needed to confirm if it is always required.  
- **Check F:** While the public attribute **onsite_service is "false"** suggests it is not required, the check was not inspected in this trajectory. This remains an **untested possibility**.  

---

### Procedure for Applying the Rules:
1. **For Check A:** Always apply, but note that it is not tied to any public attributes.  
2. **For Check B:** Apply if the supplier_tier is "premium".  
3. **For Check C:** Do not apply if the settlement_channel is "platform".  
4. **For Check D:** Apply if the settlement_channel is "platform".  
5. **For Check E:** Apply if the data_access is "anonymous".  
6. **For Check F:** Do not apply if the onsite_service is "false".  

**Submit a report** with all applicable checks, their findings, and evidence IDs. If any check is defective (e.g., inconsistent findings), use `request_changes`; otherwise, approve.  

**Note:** The skill preserves alternative explanations and distinguishes between tested and untested possibilities.
