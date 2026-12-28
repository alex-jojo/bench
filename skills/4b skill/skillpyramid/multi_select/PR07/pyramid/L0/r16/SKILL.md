---
name: multi-select-pr07-r16
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Always required** (not tied to any public attributes).  
   - **Evidence**: Applied in the trajectory (reward 1).  

2. **Check B (Account Ownership)**  
   - **Always required** (not tied to any public attributes).  
   - **Evidence**: Applied in the trajectory (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Required if** `settlement_channel` is **direct**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `settlement_channel` is `direct`.  

4. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: Not observed in the trajectory.  
   - **Policy implication**: Likely required if `settlement_channel` is **platform** (inferred from the fixed policy, but no evidence in this case).  

5. **Check E (Data Processing Terms)**  
   - **Required if** `data_access` is **personal**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `data_access` is `personal`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if** `onsite_service` is **true**.  
   - **Evidence**: Applied in the trajectory (reward 1) when `onsite_service` is `true`.  

---

### **Key Observations**
- **Tested Rules**:  
  - Checks C, E, and F are explicitly tied to public attributes (`settlement_channel`, `data_access`, `onsite_service`).  
  - Checks A and B are always required, independent of attributes.  

- **Unverified Rule**:  
  - Check D (platform payment authorization) is not tested in this trajectory. Its applicability depends on `settlement_channel` being **platform**, but no evidence is provided in this case.  

- **Defective Finding**:  
  - Check F (onsite staff credentials) was found invalid (`qualification_valid: false`), leading to `request_changes` in the report.  

---

### **Procedure for Applying Rules**
1. **Inspect all checks** (A–F) in any order.  
2. **Apply checks based on attributes**:  
   - Use `settlement_channel` to determine C/D.  
   - Use `data_access` to determine E.  
   - Use `onsite_service` to determine F.  
   - Always inspect A and B regardless of attributes.  
3. **Submit report** with findings, evidence IDs, and decision (`approve` or `request_changes`).  

---

### **Unresolved Cases**
- **Check D**: No evidence in this trajectory to confirm applicability. Further data is needed to validate its rule.  
- **Checks A and B**: No public attributes directly link to their applicability, but they are always required per the policy.  

--- 

### **Final Report Example (for a new application)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V1"}
  ],
  "decision": "request_changes"
}
```  

**Note**: Adjust based on attribute values (e.g., `settlement_channel` for C/D, `data_access` for E, `onsite_service` for F).
