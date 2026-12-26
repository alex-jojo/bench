---
name: multi-select-pr09-r20
description: |
  Supplier Application Check Applicability Rules with Reused Atomic Skills
---

### Provisional Skill: Supplier Application Check Applicability Rules  

**Supported Rules**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Trajectory R20, Step 3: Inspected with reward 1, finding "consistent" (applicant name matched credential).  
   - **Unresolved**: No counterexamples in this trajectory.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: Trajectory R20, Step 4: Inspected with reward 1 (account_owner_mismatch).  
   - **Unresolved**: No evidence of conditional applicability (e.g., tier-dependent).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R20, Step 1: Inspected with reward 1 (settlement_channel = direct).  
   - **Unresolved**: No data for `settlement_channel = platform`.  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Evidence**: Trajectory R20, Step 2: Inspected with reward 1 (data_access = personal).  
   - **Unresolved**: No data for `data_access = anonymous` or `none`.  

5. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Unresolved.  
   - **Evidence**: No inspections in this trajectory.  
   - **Possibility**: May depend on `settlement_channel = platform` (opposite of Check C).  

---

**Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.  
   - For example:  
     - If `settlement_channel = direct`, inspect **Check C**.  
     - If `data_access = personal`, inspect **Check E**.  
     - Always inspect **Check A** and **Check B**.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs from this episode.  
   - Use `request_changes` if any applicable finding is defective (e.g., Check B's "account_owner_mismatch").  
   - Complete all applicable checks even after defects.  

**Unresolved Cases**  
- **Check D**: No data to confirm if it depends on `settlement_channel = platform`.  
- **Check F**: No data to confirm if it depends on `onsite_service = true`.  
- **Check B**: No evidence of conditional applicability (e.g., tier-dependent).  

**Citations**  
- Trajectory R20, Steps 1–5: Observations for Checks A, B, C, E.  
- Policy: Each check depends on at most two attributes, independent of other checks.  

**Note**: A single example cannot establish an always/never rule. Further trajectories are needed to resolve unresolved conditions.

[reuse skill: check-a-and-f-identity-and-credentials | when: always | provides: Entity identity verification and onsite staff credential checks]
