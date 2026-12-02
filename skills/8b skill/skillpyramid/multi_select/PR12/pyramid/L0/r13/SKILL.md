---
name: multi-select-pr12-r13
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R13**
1. **Check C (Direct settlement documents)**  
   - **Applies when** `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R13, the application had `settlement_channel: direct`, and check C was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `settlement_region` (e.g., domestic vs. overseas), but no evidence is provided.  

2. **Check E (Data processing terms)**  
   - **Applies when** `data_access` is **anonymous**.  
   - **Observation**: In R13, `data_access: anonymous` and check E was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `supplier_tier` (standard/premium), but no evidence is provided.  

3. **Check B (Account ownership)**  
   - **Applies when** `supplier_tier` is **standard** (as in R13).  
   - **Observation**: In R13, `supplier_tier: standard` and check B was applied with reward 1.  
   - **Unruled-out possibilities**: Could also depend on `onsite_service` (true/false), but no evidence is provided.  

4. **Check A (Entity identity)**  
   - **Always applies** (no observed dependency on attributes).  
   - **Observation**: In R13, check A was applied with reward 1 regardless of attributes.  
   - **Unruled-out possibilities**: Could depend on `settlement_region` or `supplier_tier`, but no evidence is provided.  

5. **Check F (Onsite staff credentials)**  
   - **Not observed** in R13.  
   - **Unruled-out possibilities**: Could depend on `onsite_service` (true) or `supplier_tier` (standard).  

---

#### **Key Observations**
- **Ruled out**:  
  - Check F is not required in this case (no evidence of applicability).  
  - Check C does not apply when `settlement_channel` is **platform** (untested but implied by the policy’s two-attribute limit).  

- **Untested possibilities**:  
  - Check B may depend on `onsite_service` (true in R13).  
  - Check E may depend on `supplier_tier` (standard in R13).  
  - Check F may depend on `onsite_service` (true in R13).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel: direct` → check C.  
   - Use `data_access: anonymous` → check E.  
   - Use `supplier_tier: standard` → check B.  
   - Always inspect check A.  

2. **Submit report**:  
   - Include checks with findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Unresolved cases**:  
   - Check F’s applicability requires further testing.  
   - Dependencies for checks B, E, and F are not fully determined.  

#### **Citations**  
- **Trajectory R13**:  
  - Check C: Step 1 (`settlement_channel: direct`).  
  - Check E: Step 2 (`data_access: anonymous`).  
  - Check B: Step 3 (`supplier_tier: standard`).  
  - Check A: Step 4 (no attribute dependency).  

This skill is limited to the observed conditions in R13 and cannot generalize to all applications.
