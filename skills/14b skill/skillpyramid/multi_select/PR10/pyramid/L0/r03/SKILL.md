---
name: multi-select-pr10-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check A: Entity Identity**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Public Attributes**: No direct dependency on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is evident.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data. May be always required or context-dependent (e.g., if `supplier_tier` or `data_access` is involved).  
   - **Evidence**: Trajectory R03, step 2 (reward = 1).

2. **Check B: Account Ownership**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Likely dependent on `supplier_tier` being **premium** (as in this case).  
   - **Unresolved**: No other examples to confirm this dependency.  
   - **Evidence**: Trajectory R03, step 1 (reward = 1).

3. **Check C: Direct Settlement Documents**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **direct** (as in this case).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

4. **Check D: Platform Payment Authorization**  
   - **Observation**: Not inspected in this case.  
   - **Public Attributes**: Likely dependent on `settlement_channel` being **platform** (not applicable here).  
   - **Unresolved**: No evidence of inspection or reward.  
   - **Evidence**: None (uninspected in R03).

5. **Check E: Data Processing Terms**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `data_access` being **personal** (as in this case).  
   - **Evidence**: Trajectory R03, step 3 (reward = 1).

6. **Check F: Onsite Staff Credentials**  
   - **Observation**: Applied (reward = 1).  
   - **Public Attributes**: Dependent on `onsite_service` being **true** (as in this case).  
   - **Evidence**: Trajectory R03, step 4 (reward = 1).

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Inspect Checks Based on Public Attributes**:  
   - For **Check E**, inspect if `data_access` is **personal**.  
   - For **Check F**, inspect if `onsite_service` is **true**.  
   - For **Check B**, inspect if `supplier_tier` is **premium**.  
   - For **Check C**, inspect if `settlement_channel` is **direct**.  
   - For **Check D**, inspect if `settlement_channel` is **platform**.  
   - For **Check A**, inspect unconditionally (no attribute dependency confirmed).

2. **Compile Findings**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch` for Check A), submit a `request_changes` decision.  

3. **Submit Report**:  
   - Use `submit_report` with the compiled checks and decision.  
   - Example:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V2"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Unresolved Cases**  
- **Check A** and **Check B** require further data to confirm attribute dependencies.  
- **Check C** and **Check D** were not inspected in this trajectory; their rules remain untested.  
- **No single example establishes an always/never rule** for any check.  

#### **Citations**  
- Trajectory R03, steps 1–5 (reward = 1 for checks A, B, E, F).  
- No evidence for checks C and D in this trajectory.
