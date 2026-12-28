---
name: multi-select-pr03-r14
description: |
  Provisional Skill: Applicability Rules for Supplier Checks
---

### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the trajectory **R14** (steps 1–4), the following rules are inferred for check applicability:  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Observations**:  
  - Inspected in step 1, found consistent (applicant name "S1" matches credential name "S1").  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**: Not directly tied to any of the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **Conclusion**: The check is always required, regardless of attributes.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Observations**:  
  - Inspected in step 3, found consistent (applicant entity ID "U1" matches account owner entity ID "U1").  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**: Not directly tied to any attributes.  
- **Conclusion**: The check is always required, regardless of attributes.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required when **onsite_service = true**.  
- **Observations**:  
  - Inspected in step 2, found consistent (employer entity ID "U1" matches applicant entity ID "U1", and qualification is valid).  
  - Reward = 1 (first valid inspection).  
- **Public Attributes**:  
  - **onsite_service = true** (explicitly tied to the check).  
  - **supplier_tier = standard** (not directly tied, but part of the application context).  
- **Conclusion**: The check applies when **onsite_service = true**, regardless of supplier_tier.  

---

### Unresolved Cases and Alternative Explanations  
1. **Check C (Direct Settlement Documents)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **settlement_region** (overseas) or **settlement_channel** (direct).  
   - **Unresolved**: No evidence to confirm applicability.  

2. **Check D (Platform Payment Authorization)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **settlement_channel** (direct vs. platform).  
   - **Unresolved**: No evidence to confirm applicability.  

3. **Check E (Data Processing Terms)**:  
   - **Status**: Not inspected in this trajectory.  
   - **Possibility**: Could depend on **data_access** (none, anonymous, or personal).  
   - **Unresolved**: No evidence to confirm applicability.  

---

### Policy Summary  
- **Always Required**: Checks A, B.  
- **Conditional on Attributes**: Check F requires **onsite_service = true**.  
- **Untested**: Checks C, D, E require further evidence from other trajectories.  

### Submission Procedure  
1. **Inspect all checks**: A, B, C, D, E, F.  
2. **Apply rules**:  
   - A and B always required.  
   - F required if **onsite_service = true**.  
   - C, D, E require additional evidence from other trajectories.  
3. **Report**: Include findings and evidence IDs from valid inspections.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective.  

**Citation**: Trajectory **R14**, steps 1–4.
