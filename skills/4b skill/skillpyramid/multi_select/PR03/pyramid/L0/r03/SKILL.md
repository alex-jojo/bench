---
name: multi-select-pr03-r03
description: |
  Skill: Supplier Application Review Policy Inference
---

### Skill: Supplier Application Review Policy Inference

#### **Applicability Rules for Each Check**  
1. **Check A (Entity Identity)**  
   - **Always required** (no public attributes involved).  
   - **Observation**: Applicable in the trajectory (reward = 1).  

2. **Check B (Account Ownership)**  
   - **Always required** (no public attributes involved).  
   - **Observation**: Applicable in the trajectory (reward = 1).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel = "direct"` **and** `data_access ≠ "none"`.  
   - **Observation**: Not applicable in this case (`data_access = "none"`, reward = 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel = "platform"`.  
   - **Observation**: Untested (no trajectory data).  

5. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access ∈ ["anonymous", "personal"]`.  
   - **Observation**: Not applicable in this case (`data_access = "none"`).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service = true`.  
   - **Observation**: Not applicable in this case (`onsite_service = false`).  

---

#### **Key Inferences**  
- **Untested Possibilities**:  
  - Check D (Platform Payment Authorization) and Check E (Data Processing Terms) are untested in this trajectory.  
  - Check F (Onsite Staff Credentials) is untested in this trajectory.  

- **Evidence-Ruled-Out Possibilities**:  
  - Check C is ruled out in this case due to `data_access = "none"`, even though `settlement_channel = "direct"`.  
  - Check E is ruled out due to `data_access = "none"`, despite the policy allowing it for "anonymous" or "personal" access.  

- **Unresolved Cases**:  
  - Check D and Check F require further evidence from other trajectories to confirm their applicability.  
  - Check E’s applicability depends on `data_access`, but the current trajectory does not provide data for other `data_access` values.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check A** and **Check B** are always required.  
   - **Check C** is required if `settlement_channel = "direct"` and `data_access ≠ "none"`.  
   - **Check D** is required if `settlement_channel = "platform"`.  
   - **Check E** is required if `data_access ∈ ["anonymous", "personal"]`.  
   - **Check F** is required if `onsite_service = true`.  

2. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report` with the `checks` array containing only applicable checks.  
   - If any finding is defective, use `request_changes`; otherwise, use `approve`.  

3. **Preserve alternative explanations** for untested checks (e.g., Check D, E, F) until additional evidence is available.  

---

#### **Example Report for Current Trajectory**  
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V2"
    }
  ],
  "decision": "approve"
}
```  

**Note**: This report includes only checks A and B, as they are always required. Checks C, D, E, F are not applicable in this case.
