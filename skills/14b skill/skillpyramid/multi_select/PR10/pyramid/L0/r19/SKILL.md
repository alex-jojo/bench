---
name: multi-select-pr10-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R19)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward=1) when `supplier_name` matches the credential name.  
   - **Rule**: Likely **always required** (no attributes specified in the example).  
   - **Evidence**: Trajectory R19, step 1.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully (reward=1) even with `data_access="anonymous"` and `supplier_tier="standard"`.  
   - **Rule**: **Always required** (no dependency on attributes inferred from this example).  
   - **Evidence**: Trajectory R19, step 2.  

3. **Check F (Onsite staff credentials)**  
   - **Observation**: Not applicable (reward=0) when `onsite_service=false`.  
   - **Rule**: **Required only if `onsite_service=true`**.  
   - **Evidence**: Trajectory R19, step 3.  

#### **Untested Possibilities and Resolved Cases**
- **Checks C, D, E**: Not inspected in this trajectory. No evidence to rule out or confirm their conditions.  
  - **Unresolved**: Whether `settlement_region`/`settlement_channel` (for C/D) or `data_access` (for E) influence their applicability.  
- **Check F**: Evidence rules out applicability when `onsite_service=false`.  

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on the inferred rules:  
   - **Always inspect A and B** (no attribute conditions).  
   - **Inspect F only if `onsite_service=true`**.  
   - **Inspect C, D, E** if additional attributes (e.g., `settlement_channel="direct"`, `data_access="personal"`) are present.  
2. **Report only applicable checks** with their findings and evidence IDs.  
3. **Decision**: Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch`).  

#### **Limitations**
- This skill is based on **one trajectory** and may not generalize.  
- **No evidence** for checks C, D, E; their conditions remain unresolved.  
- A single example cannot establish "always" or "never" rules.  

**Cite**: Trajectory R19, steps 1–3.
