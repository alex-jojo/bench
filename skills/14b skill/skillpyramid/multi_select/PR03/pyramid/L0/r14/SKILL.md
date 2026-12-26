---
name: multi-select-pr03-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Rules from Observations**
- **Check F (Onsite staff credentials)** applies **if `onsite_service` is `true`**.  
  - **Evidence**: In trajectory **R14**, `onsite_service: true` triggered inspection of Check F, which returned `reward: 1` (applicable).  
  - **Observation**: The check was performed and passed, confirming its relevance to onsite service requirements.

---

#### **Unresolved Conditions (Need More Data)**
The following checks were **not inspected** in this trajectory, so their applicability rules remain **unresolved**. No definitive patterns can be inferred from a single example.  
- **Check A (Entity identity)**:  
  - Applied in R14, but no attributes (e.g., `supplier_tier`, `settlement_region`) directly correlate to its requirement.  
  - **Possibility**: Always required, or tied to `supplier_tier` (e.g., `standard` in this case).  
  - **Untested**: Whether it applies when `supplier_tier: premium` or `data_access: personal`.  

- **Check B (Account ownership)**:  
  - Applied in R14, but no attributes (e.g., `settlement_channel`, `data_access`) explain its requirement.  
  - **Possibility**: Always required, or tied to `settlement_region: overseas`.  
  - **Untested**: Whether it applies when `settlement_channel: platform`.  

- **Check C (Direct settlement documents)**:  
  - **Not inspected** in R14 despite `settlement_channel: direct`.  
  - **Possibility**: Required when `settlement_channel: direct`, but may depend on `settlement_region: overseas`.  
  - **Untested**: Whether it applies when `settlement_region: domestic`.  

- **Check D (Platform payment authorization)**:  
  - **Not inspected** in R14 (since `settlement_channel: direct`).  
  - **Possibility**: Required when `settlement_channel: platform`.  
  - **Untested**: Whether it applies when `settlement_channel: platform` and `data_access: personal`.  

- **Check E (Data processing terms)**:  
  - **Not inspected** in R14 (since `data_access: none`).  
  - **Possibility**: Required when `data_access: personal` or `anonymous`.  
  - **Untested**: Whether it applies when `data_access: anonymous`.  

---

#### **Procedure for Applying Rules**
1. **Check F**:  
   - If `onsite_service: true`, inspect Check F.  
   - Use evidence from `material_handle: M6` (as in R14) to verify staff credentials.  

2. **Other Checks**:  
   - For unresolved checks (A, B, C, D, E), **inspect all** if no prior rules are known.  
   - Use the **first successful inspection** to infer applicability (reward: 1) or inapplicability (reward: 0).  
   - **Avoid assumptions**: A single example cannot confirm always/never rules.  

3. **Report Submission**:  
   - Include **only applicable checks** (based on inspection findings).  
   - If any check returns `finding: defective`, submit `decision: request_changes`.  
   - Use `submit_report` after completing all applicable checks.  

---

#### **Caveats**
- **No attribute-based rules** are confirmed for checks A, B, C, D, or E.  
- **Trajectory R14** provides **no evidence** to rule out or confirm conditions for these checks.  
- **Future data** (e.g., applications with `settlement_channel: platform`, `data_access: personal`, or `onsite_service: false`) is needed to refine rules.  

This skill is provisional and must be updated with additional trajectories.
