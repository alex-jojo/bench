---
name: multi-select-pr08-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R19)**
- **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
  - Observed in R19: `settlement_channel: direct` → Check C was rewarded **1** (applicable).  
  - **Evidence ID**: `V3` (certificate valid, issuer verified, valid on application date).  

- **Check E (Data processing terms)** applies when `data_access` is **anonymous**.  
  - Observed in R19: `data_access: anonymous` → Check E was rewarded **1** (applicable).  
  - **Evidence ID**: `V4` (terms for purpose limitation, access control, and deletion present).  

- **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
  - Observed in R19: `onsite_service: true` → Check F was rewarded **1** (applicable).  
  - **Evidence ID**: `V1` (staff employer matches, but qualification invalid).  

- **Check A (Entity identity)** and **Check B (Account ownership)**:  
  - Applicability **not determined** from this trajectory.  
  - Both were rewarded **1** (applicable), but their conditions are **unresolved** (no attributes directly link to their applicability in this case).  

- **Check D (Platform payment authorization)**:  
  - **Untested** in this trajectory. No inspections or rewards recorded.  

---

#### **Observations and Unresolved Cases**
- **Established Conditions**:  
  - Checks C, E, and F are tied to attributes `settlement_channel`, `data_access`, and `onsite_service`, respectively.  
  - These checks are **required** when their respective attributes match the observed values.  

- **Unresolved Possibilities**:  
  - Check A and B may depend on attributes not tested here (e.g., `supplier_tier` or `settlement_region`), or they may be **always required**.  
  - Check D’s conditions remain unknown due to lack of inspection.  

- **Alternative Explanations**:  
  - A single example cannot confirm always/never rules. For instance, Check A might apply only when `supplier_tier: premium` (as in R19), but this is speculative.  
  - Check B’s applicability might depend on `settlement_region` (e.g., `domestic` in R19), but this is unproven.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** in the current application:  
   - `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, `settlement_region`.  

2. **Trigger checks** based on observed conditions:  
   - **Check C** if `settlement_channel: direct`.  
   - **Check E** if `data_access: anonymous`.  
   - **Check F** if `onsite_service: true`.  

3. **Handle unresolved checks** (A, B, D):  
   - Inspect **Check A** and **B** regardless of attributes (tentative assumption).  
   - Inspect **Check D** if `settlement_channel: platform` (hypothetical, untested).  

4. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use `request_changes` if any finding is defective (e.g., Check F’s `onsite_qualification_invalid`).  

---

#### **Citations**  
- **Trajectory R19**:  
  - Steps 1–5: Valid inspections for checks A, B, C, E, F with rewards **1**.  
  - Step 6: Report submitted with `request_changes` due to Check F’s invalid finding.  

- **Unresolved**:  
  - Check D’s conditions remain untested.  
  - Check A/B’s dependency on attributes is speculative.  

This skill is provisional and must be validated with additional trajectories.
