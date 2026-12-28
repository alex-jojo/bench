---
name: multi-select-pr12-r06
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules Based on Public Attributes:**

1. **Check C (Direct Settlement Documents):**  
   - **Applies when** `settlement_channel` is **direct**.  
   - **Does not apply** when `settlement_channel` is **platform** (as observed in this case).  
   - **Evidence:** Trajectory `R06`, step 1: `settlement_channel` is "platform" → reward 0 for check C.  

2. **Check B (Account Ownership):**  
   - **Always applies** regardless of attributes.  
   - **Evidence:** Trajectory `R06`, step 2: Reward 1 for check B, even though no explicit attribute link is observed.  

3. **Check A (Entity Identity):**  
   - **Always applies** regardless of attributes.  
   - **Evidence:** Trajectory `R06`, step 3: Reward 1 for check A, despite no direct attribute link (supplier name not part of public attributes).  

---

**Unresolved Cases:**  
- **Check D (Platform Payment Authorization):**  
  - **No evidence** in this trajectory.  
  - **Possibility:** May depend on `settlement_channel` being "platform" (as in this case), but no inspection or reward data is provided.  

- **Check E (Data Processing Terms):**  
  - **No evidence** in this trajectory.  
  - **Possibility:** May depend on `data_access` (e.g., "none" requires verification), but no inspection data is provided.  

- **Check F (Onsite Staff Credentials):**  
  - **No evidence** in this trajectory.  
  - **Possibility:** May depend on `onsite_service` (e.g., "true" requires verification), but no inspection data is provided.  

---

**Key Inferences:**  
- **Check C** is explicitly tied to `settlement_channel` (direct vs. platform).  
- **Checks B and A** are always required, but their applicability is not tied to the five public attributes (as per the policy).  
- **Unverified checks (D, E, F)** require further observations to determine their rules.  

**Procedure for New Applications:**  
1. Inspect **Check C** first if `settlement_channel` is "direct".  
2. Inspect **Checks B and A** regardless of attributes.  
3. For other checks (D, E, F), inspect only if evidence or trajectory data is available.  

**Report Submission Example (for this case):**  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```  

**Note:** This skill is based on the provided trajectory and does not assume fixed rules for untested checks (D, E, F). Further data is needed to resolve their applicability.
