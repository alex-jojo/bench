---
name: multi-select-pr06-r20
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Checks A–F:**

1. **Check A (Entity Identity)**  
   - **Always required** regardless of attributes.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 2, reward 1).  
   - **Reason**: No attribute dependencies explicitly tied to this check in the trajectory.  

2. **Check B (Account Ownership)**  
   - **Always required** regardless of attributes.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 4, reward 1).  
   - **Reason**: No attribute dependencies explicitly tied to this check in the trajectory.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when `settlement_channel` is "direct"**.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 3, reward 1).  
   - **Reason**: `settlement_channel` is "direct" in the application, matching the check's focus on direct payments.  

4. **Check D (Platform Payment Authorization)**  
   - **Required when `settlement_channel` is "platform"**.  
   - **Evidence**: Not inspected in trajectory `R20` (step 5, reward 0).  
   - **Reason**: `settlement_channel` is "direct", so this check is not triggered.  

5. **Check E (Data Processing Terms)**  
   - **Required when `data_access` is "anonymous" or "personal"**.  
   - **Evidence**: Not inspected in trajectory `R20` (step 5, reward 0).  
   - **Reason**: `data_access` is "anonymous", but the check was not applied. Unresolved: Whether this check is always required for non-"none" data access.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when `onsite_service` is "true"**.  
   - **Evidence**: Inspected and found consistent in trajectory `R20` (step 1, reward 1).  
   - **Reason**: `onsite_service` is "true", aligning with the check's focus on on-site staff.  

---

### Unresolved Possibilities and Evidence-Based Exclusions:

- **Check E**:  
  - **Untested possibility**: May be required when `data_access` is "anonymous" (as in this case).  
  - **Evidence rules out**: Not inspected in this trajectory, but the application's `data_access` is "anonymous". The check's applicability depends on `data_access` and possibly other attributes (e.g., `supplier_tier`), but no evidence in this trajectory confirms this.  

- **Check D**:  
  - **Untested possibility**: May be required when `settlement_channel` is "platform".  
  - **Evidence rules out**: `settlement_channel` is "direct", so this check is not applicable here.  

---

### Report Submission Procedure:

1. **Inspect all applicable checks**:  
   - A, B, C, F (always or attribute-dependent).  
   - D and E (attribute-dependent, but not applied in this case).  

2. **Submit findings**:  
   - Include checks A, B, C, F with findings and evidence IDs from trajectory `R20`.  
   - Exclude D and E if not applicable (e.g., `settlement_channel` is "direct", `data_access` is "anonymous" but check not applied).  

3. **Decision**:  
   - **Approve** if all applicable checks are consistent (as in trajectory `R20`).  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

**Example Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note**: This skill is based on the trajectory `R20` and assumes fixed policy. Further evidence is needed to confirm checks E and D in other cases.
