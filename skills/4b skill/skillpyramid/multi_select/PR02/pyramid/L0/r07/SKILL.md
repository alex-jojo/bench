---
name: multi-select-pr02-r07
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicable when**: The supplier's name matches the credential name (public attribute: `supplier_name` and `credential_name`).  
   - **Evidence**: Trajectory `R07`, step 1: `finding: "consistent"` (reward: 1).  
   - **Unresolved**: No evidence rules out this check in general.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant’s entity ID matches the account owner’s entity ID (public attribute: `entity_id`).  
   - **Evidence**: Trajectory `R07`, step 2: `finding: "consistent"` (reward: 1).  
   - **Unresolved**: No evidence rules out this check in general.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `personal` and `deletion_terms` are missing.  
   - **Evidence**: Trajectory `R07`, step 3: `finding: "data_terms_missing"` (reward: 1).  
   - **Untested Possibility**: If `data_access` is `personal`, is `data_terms_missing` always a defect? The evidence only confirms this case.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true` (public attribute).  
   - **Evidence**: Trajectory `R07`, step 4: `finding: "consistent"` (reward: 0).  
   - **Rules Out**: Since `onsite_service` is `false`, this check is **not required**.  

5. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_region` is `domestic` and `settlement_channel` is `direct` (public attributes).  
   - **Evidence**: Trajectory `R07`, step 5: `finding: "consistent"` (reward: 0).  
   - **Unresolved**: The reward of 0 may indicate no clear rule, but the check is **not required** in this case.  

6. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform` (public attribute).  
   - **Evidence**: Trajectory `R07`, step 6: `finding: "consistent"` (reward: 0).  
   - **Rules Out**: Since `settlement_channel` is `direct`, this check is **not required**.  

---

#### **Key Findings from Trajectory `R07`**
- **Applicable Checks**: A, B, E.  
- **Defective Check**: E (missing `deletion_terms`).  
- **Submitted Report**: Only A and B were included, leading to `approve` (incorrect).  
- **Task Success**: `false` (due to incomplete report).  

---

#### **Procedure for Submitting a Report**
1. **Inspect all checks** based on the five public attributes.  
2. **Include only applicable checks** (determined by the rules above).  
3. **If any check is defective** (e.g., E), include its finding and evidence ID.  
4. **Decision**:  
   - `approve` if all checks are consistent.  
   - `request_changes` if any check is defective.  
5. **Complete all checks** even if defects are found.  

---

#### **Unresolved Cases**
- **Check E**: The applicability depends on `data_access` being `personal`, but the evidence only confirms one case.  
- **Check F and C/D**: No clear rule exists for their applicability when `onsite_service` is `false` or `settlement_channel` is `direct`.  

---

#### **Example Report for a New Application**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  
**Reason**: Check E is defective, so the decision must be `request_changes`.  

---

**Note**: This skill is based on the trajectory provided. Further evidence may refine the rules.
