---
name: multi-select-pr02-r05
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check A: Entity identity**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In this case, `supplier_tier` was "premium", and the check was applicable (reward = 1). The check compared the applicant's name with the credential name.  
   - **Unresolved**: No other examples confirm if this rule holds for "standard" tiers or other attributes.

2. **Check B: Account ownership**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: The check was applicable (reward = 1) when `supplier_tier` was "premium". The finding was an account owner mismatch.  
   - **Unresolved**: No data on whether this check applies to "standard" tiers or other attributes.

3. **Check C: Direct settlement documents**  
   - **Does not apply when**: `settlement_channel == "direct"`  
   - **Observation**: The check had a reward = 0, and `settlement_channel` was "direct". The check was not performed in this case.  
   - **Unresolved**: No data on whether this check applies to `settlement_channel == "platform"` or other attributes.

4. **Checks D, E, F**  
   - **No evidence**: These checks were not inspected in this trajectory. Applicability rules remain unknown.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on observed attributes**:  
   - If `supplier_tier == "premium"`, inspect **Check A** and **Check B**.  
   - If `settlement_channel == "platform"`, inspect **Check C** (unconfirmed, but inferred from reward = 0 when `settlement_channel == "direct"`).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., A and B in this case).  
   - If any applicable check has a defective finding (e.g., B had `account_owner_mismatch`), submit `request_changes`.  

3. **Reserve calls**:  
   - Use 1 call for submission after inspecting all applicable checks.  

---

#### **Unresolved Cases**  
- **Check C**: No evidence confirms applicability for `settlement_channel == "platform"` or other attributes.  
- **Checks D, E, F**: No data to infer rules.  
- **Check A/B**: No data to confirm if rules apply to `supplier_tier == "standard"`.  

**Cite**: Trajectory R05, steps 1–4 (checks A, B, C).
