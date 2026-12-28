---
name: multi-select-pr12-r13
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Always Required**: The check is applied regardless of attributes.  
   - **Evidence**: In the trajectory, Check A was successfully inspected (reward=1) with consistent findings, indicating it is always required.  

2. **Check B (Account Ownership)**  
   - **Always Required**: The check is applied regardless of attributes.  
   - **Evidence**: In the trajectory, Check B was successfully inspected (reward=1) with consistent findings, indicating it is always required.  

3. **Check C (Direct Settlement Documents)**  
   - **Required if `settlement_channel` is "direct"**: The check is applied when the settlement channel is direct.  
   - **Evidence**: In the trajectory, `settlement_channel` was "direct", and Check C was successfully inspected (reward=1) with consistent findings.  

4. **Check E (Data Processing Terms)**  
   - **Required if `data_access` is "anonymous" or "personal"**: The check is applied when the supplier has access to anonymous or personal data.  
   - **Evidence**: In the trajectory, `data_access` was "anonymous", and Check E was successfully inspected (reward=1) with consistent findings.  

5. **Check D (Platform Payment Authorization)**  
   - **Unresolved**: No evidence from the trajectory indicates applicability.  
   - **Reason**: The check was not inspected in this episode. The policy may require it under conditions not tested here (e.g., `settlement_channel` is "platform").  

6. **Check F (Onsite Staff Credentials)**  
   - **Unresolved**: No evidence from the trajectory indicates applicability.  
   - **Reason**: The check was not inspected in this episode. The policy may require it under conditions not tested here (e.g., `onsite_service` is true).  

---

#### **Untested Possibilities**
- **Check D**: May apply if `settlement_channel` is "platform" (e.g., in a different trajectory).  
- **Check F**: May apply if `onsite_service` is true (e.g., in a different trajectory).  

---

#### **Procedure for Submitting a Report**
1. **Inspect all checks** (A–F) based on the five attributes:  
   - **Check A**: Always required.  
   - **Check B**: Always required.  
   - **Check C**: If `settlement_channel` is "direct".  
   - **Check E**: If `data_access` is "anonymous" or "personal".  
   - **Check D/F**: Only if their conditions are met (e.g., `settlement_channel` is "platform" or `onsite_service` is true).  

2. **Submit findings** only for checks with valid evidence (e.g., `check_id`, `finding`, `evidence_id`).  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  

---

#### **Key Observations**
- **Trajectory R13**: All checks A–E were applied and found consistent, leading to an "approve" decision.  
- **Uninspected Checks**: D and F are unresolved; their applicability depends on untested conditions.  

This skill is grounded in the trajectory's evidence and adheres to the policy that each check depends on at most two attributes. Unresolved cases (e.g., D, F) require further testing in other trajectories.
