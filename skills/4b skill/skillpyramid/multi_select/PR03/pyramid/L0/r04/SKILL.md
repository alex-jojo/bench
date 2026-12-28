---
name: multi-select-pr03-r04
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
Based on the trajectory's observations and public attributes, the following rules govern the applicability of each check:

1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Evidence**: The check was inspected and found consistent (reward 1) in the trajectory, indicating it applies regardless of attributes.  
   - **Unresolved**: The policy states checks depend on at most two attributes, but this check’s applicability is not tied to the public attributes (e.g., supplier_tier, settlement_region).  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Evidence**: The check was inspected and found consistent (reward 1), but no public attributes (e.g., settlement_region, data_access) are explicitly linked to its applicability.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Required when `settlement_channel = "direct"`.  
   - **Evidence**: The application’s `settlement_channel` is "direct", and the check was inspected and found consistent (reward 1).  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: Required when `settlement_channel = "platform"`.  
   - **Evidence**: The application’s `settlement_channel` is "direct", so the check was not applicable (reward 0).  

5. **Check E (Data Processing Terms)**  
   - **Condition**: Required when `data_access = "personal"`.  
   - **Evidence**: The application’s `data_access` is "personal", and the check was inspected and found consistent (reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Required when `onsite_service = true`.  
   - **Evidence**: The application’s `onsite_service` is "false", so the check was not applicable (reward 0).  

---

### **Untested Possibilities vs. Evidence-Ruled-Out Cases**
- **Untested**:  
  - **Check A and B**: No evidence in the trajectory links these checks to public attributes (e.g., supplier_tier, settlement_region). Their applicability remains unconfirmed by the policy’s constraints.  
- **Evidence-Ruled-Out**:  
  - **Check D and F**: The application’s `settlement_channel = "direct"` and `onsite_service = "false"` explicitly rule out their applicability.  

---

### **Key Observations**
- **Check C and E** are triggered by specific public attributes (`settlement_channel` and `data_access`), aligning with the policy’s requirement that checks depend on at most two attributes.  
- **Checks A and B** are unexplained by the public attributes, but their applicability was confirmed in the trajectory.  
- **Check F** is excluded due to `onsite_service = false`, consistent with the policy’s independence from material quality or action order.  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** (A–F) in any order.  
2. **Determine applicability** based on the above rules.  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

**Trajectory Cited**: R04 (steps 1–7).  
**Unresolved**: The applicability of Checks A and B remains unconfirmed by public attributes.
