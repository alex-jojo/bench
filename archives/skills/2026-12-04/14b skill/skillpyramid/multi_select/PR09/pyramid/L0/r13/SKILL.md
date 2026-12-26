---
name: multi-select-pr09-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R13**
1. **Check A (Entity identity)**  
   - **Observations**: Applied successfully (reward 1) in this case.  
   - **Rule**: Always required, independent of attributes.  
   - **Unresolved**: No counterexamples observed; cannot confirm if always required.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied successfully (reward 1).  
   - **Rule**: Always required, independent of attributes.  
   - **Unresolved**: No counterexamples observed; cannot confirm if always required.  

3. **Check E (Data processing terms)**  
   - **Observations**: Inspected (reward 0), but not required.  
   - **Rule**: **Inapplicable** when `data_access` is `none`.  
   - **Evidence**: In this case, `data_access: none` → check E not required.  
   - **Unresolved**: No data on cases where `data_access` is `personal` or `anonymous`.  

4. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `settlement_channel` is `direct`.  
   - **Unresolved**: No evidence from this trajectory.  

5. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `settlement_channel` is `platform`.  
   - **Unresolved**: No evidence from this trajectory.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected.  
   - **Hypothesis**: Required if `onsite_service` is `true`.  
   - **Unresolved**: In this case, `onsite_service: false` → not required.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on the following conditions:  
   - **Always inspect**: A, B (no attribute dependencies observed).  
   - **Conditional checks**:  
     - **C**: If `settlement_channel` is `direct`.  
     - **D**: If `settlement_channel` is `platform`.  
     - **E**: If `data_access` is `personal` or `anonymous`.  
     - **F**: If `onsite_service` is `true`.  

2. **Report only applicable checks** (those with reward 1 or valid findings).  
   - Exclude checks with reward 0 (e.g., E in this case).  
   - Include findings and evidence IDs from successful inspections.  

3. **Decision**:  
   - **Approve** if all applicable checks have `finding: consistent`.  
   - **Request changes** if any applicable check has `finding: defective`.  

---

#### **Unresolved Cases**
- **Check C, D, E, F**: Need additional trajectories to confirm rules.  
- **Check A/B**: Need counterexamples to rule out "always required" status.  

#### **Citations**
- **Trajectory R13**:  
  - Check E: `data_access: none` → reward 0 (inapplicable).  
  - Checks A/B: reward 1 (applicable).  

--- 

**Note**: This skill is provisional. Further data is required to confirm conditional rules for checks C, D, E, F.
