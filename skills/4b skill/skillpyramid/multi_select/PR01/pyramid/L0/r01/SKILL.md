---
name: multi-select-pr01-r01
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules  
**Description:**  
Based on the trajectory, the applicability of each check depends on at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

---

### **Check A: Entity Identity**  
- **Applicability:** Always required.  
- **Observations:**  
  - Applied when `data_access` is `personal` (trajectory: reward 1, finding "consistent").  
  - No attribute dependency explicitly tied to the check, but `data_access` is `personal` in this case.  
- **Unresolved:** No evidence rules out applicability in other scenarios.  

---

### **Check B: Account Ownership**  
- **Applicability:** Always required.  
- **Observations:**  
  - Applied when `supplier_tier` is `standard` (trajectory: reward 1, finding "consistent").  
  - No attribute dependency explicitly tied to the check, but `supplier_tier` is `standard` in this case.  
- **Unresolved:** No evidence rules out applicability in other scenarios.  

---

### **Check C: Direct Settlement Documents**  
- **Applicability:** Requires `settlement_channel` to be `direct`.  
- **Observations:**  
  - Applied when `settlement_channel` is `direct` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `settlement_channel` is `platform`, this check does not apply.  
- **Evidence:** Trajectory step 2 (reward 1) confirms applicability for `direct`.  

---

### **Check D: Platform Payment Authorization**  
- **Applicability:** Requires `settlement_channel` to be `platform`.  
- **Observations:**  
  - **Not applied** in this case (trajectory: reward 0, finding "consistent").  
  - **Rules out:** When `settlement_channel` is `direct`, this check does not apply.  
- **Unresolved:** No evidence for applicability in other scenarios.  

---

### **Check E: Data Processing Terms**  
- **Applicability:** Requires `data_access` to be `personal`.  
- **Observations:**  
  - Applied when `data_access` is `personal` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `data_access` is `anonymous`, this check may not apply.  
- **Evidence:** Trajectory step 5 (reward 1) confirms applicability for `personal`.  

---

### **Check F: Onsite Staff Credentials**  
- **Applicability:** Requires `onsite_service` to be `true`.  
- **Observations:**  
  - Applied when `onsite_service` is `true` (trajectory: reward 1, finding "consistent").  
  - **Untested possibility:** If `onsite_service` is `false`, this check does not apply.  
- **Evidence:** Trajectory step 1 (reward 1) confirms applicability for `true`.  

---

### **Unresolved Cases**  
- **Check D:** No evidence confirms applicability when `settlement_channel` is `platform`.  
- **Check A/B:** No explicit attribute dependency is tied to these checks, but they are always required based on the trajectory.  
- **Check E:** No evidence rules out applicability for `data_access` other than `personal`.  

---

### **Procedure for Applying Rules**  
1. **Check C:** If `settlement_channel` is `direct`, apply.  
2. **Check D:** If `settlement_channel` is `platform`, apply.  
3. **Check E:** If `data_access` is `personal`, apply.  
4. **Check F:** If `onsite_service` is `true`, apply.  
5. **Check A/B:** Always apply, regardless of attributes.  

**Submit a report** with all applicable checks, their findings, and evidence IDs (e.g., `V1`, `V2`, etc.), and decide `approve` if all findings are consistent.  

**Example Report (from trajectory):**  
```json
{
  "checks": [
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```  

**Note:** Always include all applicable checks, even if defects are found.
