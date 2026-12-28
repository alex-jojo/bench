---
name: multi-select-pr12-r07
description: |
  Skill: Applicability Rules for Supplier Review Checks
---

### Skill: Applicability Rules for Supplier Review Checks  
**Based on the trajectory R07, the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicable when**: `supplier_tier` is **"premium"**.  
- **Evidence**: In the trajectory, check A was successfully inspected (reward 1) with a consistent finding, and the supplier_tier is "premium".  

#### **Check B (Account Ownership)**  
- **Applicable when**: `data_access` is **"personal"**.  
- **Evidence**: Check B was successfully inspected (reward 1) with consistent findings, and the data_access is "personal".  

#### **Check E (Data Processing Terms)**  
- **Applicable when**: `data_access` is **"personal"**.  
- **Evidence**: Check E was successfully inspected (reward 1) with consistent findings, and the data_access is "personal".  

---

### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**: Not tested in this trajectory. Applicability depends on `settlement_region` and `settlement_channel`, but no evidence is provided.  
- **Check D (Platform Payment Authorization)**: Not tested. Applicability may depend on `settlement_channel` (direct/platform) and `settlement_region`, but no evidence is provided.  
- **Check F (Onsite Staff Credentials)**: Not tested. Applicability may depend on `onsite_service` (true/false) and `data_access`, but no evidence is provided.  

---

### **Key Distinguishments**  
- **Tested Possibility**: Checks **A, B, E** are applicable under specific public attributes (supplier_tier, data_access).  
- **Untested Possibility**: Checks **C, D, F** are not evaluated in this trajectory, so their applicability remains unresolved.  

---

### **Procedure for Applying Rules**  
1. **For Check A**: Inspect if `supplier_tier` is "premium".  
2. **For Check B**: Inspect if `data_access` is "personal".  
3. **For Check E**: Inspect if `data_access` is "personal".  
4. **For Other Checks**: No evidence is available to determine applicability.  

---

### **Final Report Structure**  
If all checks are inspected:  
- Include **A, B, E** if their conditions are met.  
- Include **C, D, F** only if their applicability is confirmed by evidence.  
- Use `request_changes` if any finding is defective; otherwise, `approve`.  

**Example Report (from R07):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note**: This report is based on the trajectory's observed conditions. Unresolved checks (C, D, F) are excluded to avoid overreach.
