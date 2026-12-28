---
name: multi-select-pr09-r16
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applicable when**: The supplier's name matches the credential name (observed in trajectory `R16`, step 4).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V4`).  
   - **Reward**: 1 (first valid inspection for correct application).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID (observed in trajectory `R16`, step 5).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V5`).  
   - **Reward**: 1 (first valid inspection for correct application).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: The settlement channel is `direct` (observed in trajectory `R16`, step 3).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V3`).  
   - **Reward**: 1 (first valid inspection for correct application).  

4. **Check E (Data Processing Terms)**  
   - **Not applicable** (observed in trajectory `R16`, step 1).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V1`).  
   - **Reward**: 0 (first valid inspection for incorrect application or non-applicability).  
   - **Unresolved**: The check was inspected but not labeled as applicable, despite consistent findings.  

5. **Check F (Onsite Staff Credentials)**  
   - **Not applicable** (observed in trajectory `R16`, step 6).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V6`).  
   - **Reward**: 0 (first valid inspection for incorrect application or non-applicability).  
   - **Unresolved**: The check was inspected but not labeled as applicable, despite consistent findings.  

6. **Check D (Platform Payment Authorization)**  
   - **Not applicable** (observed in trajectory `R16`, step 2).  
   - **Evidence**: Consistent (finding: `consistent`, evidence ID: `V2`).  
   - **Reward**: 0 (first valid inspection for incorrect application or non-applicability).  
   - **Unresolved**: The check was inspected but not labeled as applicable, despite consistent findings.  

---

#### **Unresolved Cases**
- **Check E**: Despite consistent findings, the check was not labeled as applicable. This suggests the policy may not require checks based on `data_access` when it is `none`.  
- **Check F**: The check was inspected but not labeled as applicable, despite consistent findings. This may indicate the policy does not require checks for `onsite_service` when it is `false`.  
- **Check D**: The check was inspected but not labeled as applicable, despite consistent findings. This may indicate the policy does not require checks for `settlement_channel` when it is `direct`.  

---

#### **Procedure for Submitting a Report**
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** in the report.  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Submit the report** with `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  
5. **Complete all applicable checks** even if a defect is found.  

#### **Example Report (Based on Trajectory R16)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note**: The submission in trajectory `R16` omitted check C, which was applicable. This may indicate a procedural error in the submission process.  

---

#### **Key Policy Inference**
- **Applicability depends on at most two attributes**:  
  - **Check A/B**: Entity attributes (`supplier_name`, `entity_id`).  
  - **Check C**: `settlement_channel` (direct).  
- **Untested possibilities**:  
  - **Check E/F/D**: May depend on `data_access`, `onsite_service`, or `settlement_channel`, but evidence does not confirm their applicability.  
- **Preserved alternative explanations**:  
  - Checks E, F, and D may be conditionally applicable but were not labeled as such in the trajectory. Further evidence is required to confirm their applicability.
