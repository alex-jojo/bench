---
name: multi-select-pr04-r01
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Applicable Checks and Conditions**
1. **Check A (Entity Identity)**  
   - **Applies when**: The applicant's name matches the credential name (always true in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Attributes**: No direct dependency on the five public attributes (inferred from reward 1).  

2. **Check B (Account Ownership)**  
   - **Applies when**: The applicant's entity ID matches the account owner's entity ID (always true in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Attributes**: No direct dependency on the five public attributes (inferred from reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: The document is valid, issuer verified, and valid on the application date (always true in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Attributes**: No direct dependency on the five public attributes (inferred from reward 1).  

4. **Check E (Data Processing Terms)**  
   - **Applies when**: Purpose limitations, access controls, and deletion terms are all present (always true in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Attributes**: Data access (`personal`) is a direct dependency.  

5. **Check D (Platform Payment Authorization)**  
   - **Does not apply**.  
   - **Evidence**: Reward 0 (first valid inspection of this check on this application).  
   - **Attributes**: Settlement channel is `direct` (not `platform`), so the check is irrelevant.  

6. **Check F (Onsite Staff Credentials)**  
   - **Does not apply**.  
   - **Evidence**: Reward 0 (first valid inspection of this check on this application).  
   - **Attributes**: `onsite_service` is `false`, so the check is irrelevant.  

---

#### **Unresolved Cases**
- **Check F**: The submission report includes this check, but its reward is 0. This suggests a contradiction between the reward system and the submission logic. However, based on the reward rules, check F does not apply.  
- **Check D**: The reward is 0, but the finding is consistent. This could indicate a defective material (reward 1) or a misinterpretation of applicability. Further evidence is needed to resolve this ambiguity.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks in any order**.  
2. **Check A, B, C, E** apply based on their consistent findings and reward 1.  
3. **Check D and F** do not apply (reward 0) and are excluded from the report.  
4. **Submit a report** with only checks A, B, C, E, and decision `approve` if all findings are consistent.  

#### **Final Report Example**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

#### **Key Inference**
- **Check E** depends on `data_access` (`personal`).  
- **Checks A, B, C** are always applicable (no dependency on public attributes).  
- **Checks D and F** are not applicable due to attribute mismatches.  

This skill is grounded in the trajectory's reward system and evidence, preserving alternative explanations for unresolved cases.
