---
name: multi-select-pr06-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules**
1. **Check D (Platform payment authorization)** applies **when `settlement_channel` is `platform`**.  
   - **Evidence**: In trajectory R12, the check was inspected and rewarded `1` for application `P1` with `settlement_channel: platform`.  
   - **Observation**: The check's success aligns with the `settlement_channel` attribute, suggesting this is a required condition for Check D.  

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Untested possibility**: May apply universally (no attribute dependency) or only under specific conditions (e.g., `supplier_tier: premium`).  
  - **Evidence**: Applied in R12 (reward `1`) but no attribute correlation is evident. Requires further data to confirm.  

- **Check B (Account ownership)**:  
  - **Untested possibility**: May depend on `supplier_tier` or `data_access`.  
  - **Evidence**: Applied in R12 (reward `1`) but no attribute dependency is clear.  

- **Checks C, E, F**:  
  - **Untested**: No inspections were recorded in R12.  
  - **Possible dependencies**:  
    - **C (Direct settlement documents)**: Likely tied to `settlement_channel: direct`.  
    - **E (Data processing terms)**: May depend on `data_access: personal`.  
    - **F (Onsite staff credentials)**: Likely tied to `onsite_service: true`.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check D** if `settlement_channel` is `platform`.  
   - Use `inspect(application_id, "D")`.  
   - Include findings and evidence in the report if applicable.  

2. **Inspect other checks** based on unresolved conditions (see above).  
   - Example: If `data_access` is `personal`, inspect Check E.  

3. **Submit report** with only applicable checks (based on findings and evidence).  
   - Use `submit_report(application_id, {checks: [...], decision: "approve" or "request_changes"})`.  

---

#### **Caveats**
- **No single example confirms universal rules** (e.g., Check D may not apply to all `platform` cases).  
- **Unresolved checks** (A, B, C, E, F) require further inspection in future applications to refine dependencies.  
- **Material defects** (e.g., mismatched entity IDs) may still earn reward `1` but require `request_changes`.  

**Trajectory Reference**: R12 (step 3 for Check D).
