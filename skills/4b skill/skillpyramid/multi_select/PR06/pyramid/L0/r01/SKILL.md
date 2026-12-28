---
name: multi-select-pr06-r01
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Based on the trajectory R01 (T08), the following rules are inferred for check applicability:**  

---

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) and found consistent, regardless of public attributes.  
- **Unresolved**: No public attribute (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly correlates with this check’s applicability in this case.  

---

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) and found consistent.  
- **Unresolved**: No public attribute directly correlates with this check’s applicability in this case.  

---

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: The check was applied (reward 1) and found consistent because the application’s **settlement_channel is "direct"**.  
- **Rule**: If **settlement_channel = direct**, then **Check C is required**.  

---

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Untested.  
- **Evidence**: Not inspected in this trajectory.  
- **Unresolved**: May depend on **settlement_channel = platform** and **data_access** (e.g., personal).  

---

#### **Check E (Data Processing Terms)**  
- **Applicability**: Untested.  
- **Evidence**: Not inspected in this trajectory.  
- **Unresolved**: May depend on **data_access** (e.g., personal).  

---

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service is true**.  
- **Evidence**: The check was applied (reward 1) and found invalid because the application’s **onsite_service is true**.  
- **Rule**: If **onsite_service = true**, then **Check F is required**.  

---

### **Key Observations**  
- **Tested Rules**:  
  - **Check C** is required when **settlement_channel = direct**.  
  - **Check F** is required when **onsite_service = true**.  
- **Untested Rules**:  
  - **Check D** and **Check E** are untested and may depend on **settlement_channel** and **data_access**.  
  - **Check A** and **Check B** are always required but their applicability is not tied to public attributes in this case.  

### **Unresolved Cases**  
- **Check A** and **Check B** may depend on attributes not captured in this trajectory (e.g., supplier_tier or data_access).  
- **Check D** and **Check E** require further evidence to determine their conditions.  

### **Procedure for Future Applications**  
1. **Check C**: Inspect if **settlement_channel = direct**.  
2. **Check F**: Inspect if **onsite_service = true**.  
3. **Check A and B**: Always inspect, as they are required regardless of attributes.  
4. **Check D and E**: Inspect if **settlement_channel = platform** or **data_access = personal**.  

This skill is based on the trajectory R01 (T08) and applies to the fixed policy described. Further evidence is needed to confirm untested checks.
