---
name: multi-select-pr01-r03
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory, the following checks are determined to apply under specific conditions:  

1. **Check A (Entity Identity)**  
   - **Condition**: `data_access = "anonymous"` and `supplier_tier = "standard"`  
   - **Observation**: The check was inspected and found consistent (reward: 1). The application has `data_access: "anonymous"` and `supplier_tier: "standard"`.  

2. **Check B (Account Ownership)**  
   - **Condition**: `supplier_tier = "standard"`  
   - **Observation**: The check was inspected and found consistent (reward: 1). The application has `supplier_tier: "standard"`.  

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: `settlement_channel = "direct"`  
   - **Observation**: The check was inspected but found inconsistent (reward: 0). The application has `settlement_channel: "platform"`, which rules out applicability.  

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: `settlement_channel = "platform"`  
   - **Observation**: Untested. The application has `settlement_channel: "platform"`, but the check was not inspected.  

5. **Check E (Data Processing Terms)**  
   - **Condition**: `data_access = "personal"`  
   - **Observation**: The check is untested. The application has `data_access: "anonymous"`, which may rule out applicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: `onsite_service = true`  
   - **Observation**: The check is untested. The application has `onsite_service: false`, which may rule out applicability.  

---

#### **Unresolved Cases**  
- **Check D**: Not inspected in this trajectory. The condition `settlement_channel = "platform"` is met, but the check’s applicability remains unconfirmed.  
- **Check E**: Not inspected. The condition `data_access = "personal"` is not met, but this does not definitively rule out applicability.  
- **Check F**: Not inspected. The condition `onsite_service = true` is not met, but this does not definitively rule out applicability.  

---

#### **Policy Inference**  
- **Check A** applies when `data_access` is "anonymous" and `supplier_tier` is "standard".  
- **Check B** applies when `supplier_tier` is "standard".  
- **Check C** is not applicable when `settlement_channel` is "platform".  
- **Other checks (D, E, F)** are untested and require further evidence to confirm their conditions.  

---

#### **Procedure for Application**  
For a new application, inspect all checks based on the five public attributes:  
1. **Check A**: If `data_access = "anonymous"` and `supplier_tier = "standard"`.  
2. **Check B**: If `supplier_tier = "standard"`.  
3. **Check C**: If `settlement_channel = "direct"`.  
4. **Check D**: If `settlement_channel = "platform"`.  
5. **Check E**: If `data_access = "personal"`.  
6. **Check F**: If `onsite_service = true`.  

Submit a report with findings and evidence IDs for all applicable checks, and decide "approve" or "request_changes" based on observed results.  

**Note**: Untested checks (D, E, F) require additional evidence to determine their applicability.
