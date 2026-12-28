---
name: multi-select-pr01-r05
description: |
  Skill Output
---

### Skill Output

#### **Applicability Rules for Checks**
1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In the trajectory, `data_access` was **personal**, and the check was applied (reward 1). The finding was **consistent** (applicant name matched credential).  
   - **Untested possibility**: Could the check also apply when `settlement_region` is **domestic**? (No evidence here.)  

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: The supplier’s tier was **premium**, and the check was applied (reward 1). The finding was **account_owner_mismatch**.  
   - **Untested possibility**: Could the check also apply when `onsite_service` is **false**? (No evidence here.)  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: `data_access` was **personal**, and the check was applied (reward 1). The finding was **consistent** (terms included purpose limitation, access control, and deletion).  
   - **Untested possibility**: Could the check also apply when `settlement_channel` is **direct**? (No evidence here.)  

---

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**: Not inspected in the trajectory. Could depend on `settlement_region` (domestic) and `settlement_channel` (direct).  
- **Check D (Platform payment authorization)**: Not inspected. Could depend on `settlement_channel` (direct) or `supplier_tier` (premium).  
- **Check F (Onsite staff credentials)**: Not inspected. Could depend on `onsite_service` (false) or `supplier_tier` (premium).  

---

#### **Procedure for Applying Rules**
1. **Check A**: If `data_access` is **personal**, inspect and verify entity name consistency.  
2. **Check B**: If `supplier_tier` is **premium**, inspect and compare account owner entity IDs.  
3. **Check E**: If `data_access` is **personal**, inspect and verify data processing terms.  
4. **Other checks (C, D, F)**: Inspect based on unresolved attribute combinations (e.g., `settlement_region` and `settlement_channel` for C, or `settlement_channel` and `supplier_tier` for D).  

---

#### **Final Report Structure**
- **Checks**: Include only those with confirmed applicability (A, B, E).  
- **Findings**: Use evidence IDs from successful inspections (e.g., `V1` for B, `V2` for A, `V3` for E).  
- **Decision**: `request_changes` if any finding is defective (e.g., account owner mismatch in B).  

**Example Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note**: Uninspected checks (C, D, F) are not included unless additional evidence confirms their applicability.
