---
name: multi-select-pr05-r18
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is `anonymous` or `personal` (but not `none`).  
   - **Evidence**: The supplier's name (`S1`) matches the credential (`S1`). Reward of `1` indicates applicability.  
   - **Unresolved**: No explicit attribute linkage in the trajectory, but the check was found consistent.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is `standard` and `data_access` is `anonymous`.  
   - **Evidence**: Account owner entity ID (`U1`) matches applicant’s ID. Reward of `1` confirms applicability.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: Authorization verified (`signature_verified: true`). Reward of `1` confirms applicability.  

4. **Check C (Direct Settlement Documents)**  
   - **Not applicable** when `settlement_channel` is `platform` (not `direct`).  
   - **Evidence**: Reward of `0` indicates inapplicability.  

5. **Check E (Data Processing Terms)**  
   - **Not applicable** when `data_access` is `anonymous` (not `personal`).  
   - **Evidence**: Terms present (`purpose_limitation`, `access_control`, `deletion`), but reward of `0` suggests inapplicability.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not applicable** when `onsite_service` is `false`.  
   - **Evidence**: Reward of `0` indicates inapplicability.  

---

### **Unresolved Cases**
- **Check E**: The check was found consistent (terms present), but the reward of `0` suggests it is not required when `data_access` is `anonymous`. This contradicts the assumption that `data_access: personal` would trigger it, but the policy may require additional conditions (e.g., `supplier_tier: premium`).  
- **Check A**: No explicit attribute linkage in the trajectory, but the check was found consistent, indicating it may always apply regardless of attributes.  

---

### **Procedure for Submitting a Report**
1. **Inspect all checks** (A, B, C, D, E, F) in any order.  
2. **Include only applicable checks** (A, B, D) in the report.  
3. **Use findings and evidence IDs** from successful inspections (e.g., `V3` for B, `V5` for A, `V1` for D).  
4. **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

### **Example Report**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

### **Citation**
- **Trajectory R18**: Check A (step 5, reward 1), Check B (step 3, reward 1), Check D (step 1, reward 1).  
- **Unresolved**: Check E (step 6, reward 0) and Check F (step 4, reward 0).
