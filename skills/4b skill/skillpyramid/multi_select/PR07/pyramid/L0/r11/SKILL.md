---
name: multi-select-pr07-r11
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Observation**: Inspected first and found consistent (reward 1). The check compares the applicant's name to the credential, which matched. No public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) influence this check.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Observation**: Inspected and found a mismatch (reward 1). The check compares the applicant's entity ID to the account owner's, but the public attributes do not directly relate to entity IDs. The policy allows checks based on at most two attributes, but this check appears unrelated to any public attribute.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required if **settlement_channel is platform**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to the **settlement_channel** being platform, which matches the application's value.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required if **data_access is personal**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to **data_access** being personal, which matches the application's value.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required if **onsite_service is true**.  
- **Observation**: Inspected and found consistent (reward 1). The check is tied to **onsite_service** being true, which matches the application's value.  

---

### **Unresolved Cases**  
- **Check B**: The check’s applicability does not depend on any public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). While the policy allows checks based on at most two attributes, this check appears to be always required regardless of attributes, which may conflict with the policy’s constraints.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check D**: Include if **settlement_channel is platform**.  
4. **Check E**: Include if **data_access is personal**.  
5. **Check F**: Include if **onsite_service is true**.  

**Submit Report**: Include all applicable checks with their findings and evidence IDs. If any check shows a defect (e.g., Check B’s mismatch), use `request_changes`; otherwise, use `approve`.  

**Example**: For the given application (settlement_channel: platform, data_access: personal, onsite_service: true), include Checks A, B, D, E, F. If Check B’s finding is a mismatch, submit `request_changes`.  

**Citation**: Trajectory R11, steps 1–6.
