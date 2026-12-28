---
name: multi-select-pr09-r19
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable Always**: The check compares the applicant's name with the credential. The reward was **1**, confirming it is always required regardless of other attributes.  
   - **Evidence**: Consistent match between `supplier_name` and `credential_name`.  

2. **Check B (Account Ownership)**  
   - **Applicable Always**: Compares the account owner's entity ID with the applicant's. The reward was **1**, indicating it is always required.  
   - **Evidence**: Mismatch between `account_owner_entity_id` (U2) and `applicant_entity_id` (U1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable When**: `settlement_channel` is **direct**.  
   - **Evidence**: Not applicable here (channel is **platform**), reward was **0**.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable When**: `settlement_channel` is **platform** and `settlement_region` is **overseas**.  
   - **Evidence**: Applied and found consistent, but reward was **0** (untested possibility). This may indicate a rule exception or unverified condition.  

5. **Check E (Data Processing Terms)**  
   - **Applicable When**: `data_access` is **personal**.  
   - **Evidence**: Not applicable here (data access is **anonymous**), reward was **0**.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service` is **true**.  
   - **Evidence**: Not applicable here (onsite service is **false**), reward was **0**.  

---

#### **Unresolved Cases**
- **Check D**: Despite matching `settlement_channel` (platform) and `settlement_region` (overseas), the reward was **0**, suggesting the check is **not applicable** in this context. This may be an untested possibility or a policy exception.  
- **Check E**: The check is applicable when `data_access` is **personal**, but here it is **anonymous**, so it is **not applicable**.  

---

#### **Policy Summary**
- **Always Required**: Checks A and B.  
- **Conditional on Attributes**:  
  - C: `settlement_channel = direct`  
  - D: `settlement_channel = platform` and `settlement_region = overseas` (untested in this case).  
  - E: `data_access = personal`  
  - F: `onsite_service = true`  

- **Unverified**: Check D’s applicability in this case (region and channel match, but reward was 0).  

---

#### **Report Submission Procedure**
1. **Inspect All Checks**: Apply checks A, B, C, D, E, F in any order.  
2. **Include Only Applicable Checks**: Based on the above rules.  
3. **Use Findings and Evidence IDs**: From successful inspections (e.g., Check A: `V5`, Check B: `V6`).  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check shows a defect (e.g., Check B’s mismatch).  

**Example Report**:  
```json
{
  "checks": [
    { "check_id": "A", "finding": "consistent", "evidence_id": "V5" },
    { "check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V6" }
  ],
  "decision": "request_changes"
}
```  

**Note**: Check D’s applicability remains unresolved due to conflicting evidence.
