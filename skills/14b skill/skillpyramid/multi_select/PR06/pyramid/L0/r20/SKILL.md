---
name: multi-select-pr06-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R20)**

1. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R20, `settlement_channel` was "direct", and the check was applied successfully.  
   - **Evidence**: `observation.reward = 1` for check C in step 3.

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service` was "true", and the check was applied successfully.  
   - **Evidence**: `observation.reward = 1` for check F in step 1.

3. **Check A (Entity Identity)**  
   - **Unresolved condition**: The check was applied, but no direct attribute link is evident (e.g., `supplier_name` matches credential name).  
   - **Observation**: Check A was applied successfully in step 2, but its dependency on attributes (e.g., `supplier_name`, `data_access`, or `supplier_tier`) is unclear.  
   - **Untested possibility**: May depend on `supplier_name` or `data_access` (e.g., non-"none" access).  

4. **Check B (Account Ownership)**  
   - **Unresolved condition**: Applied successfully, but no clear attribute dependency (e.g., `supplier_tier` or `account_owner_entity_id`).  
   - **Observation**: Check B was applied in step 4, but the rule for its applicability is indeterminate.  

5. **Check D (Platform Payment Authorization)**  
   - **Untested possibility**: Likely applies when `settlement_channel` is **platform** (not tested in this trajectory).  
   - **Observation**: Not applied in R20, as `settlement_channel` was "direct".  

6. **Check E (Data Processing Terms)**  
   - **Untested possibility**: May apply when `data_access` is **personal** (not tested in this trajectory).  
   - **Observation**: Not applied in R20, as `data_access` was "anonymous".  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect(P1, C)` if `settlement_channel` is "direct".  
   - Use `inspect(P1, F)` if `onsite_service` is "true".  
   - For checks A, B, D, E, inspect if unresolved conditions match (e.g., test D when `settlement_channel` is "platform").  

2. **Submit report**:  
   - Include only checks with `observation.reward = 1` (e.g., C, F in R20).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: "approve" if all applicable checks are consistent; "request_changes" if any defective findings are found.  

---

#### **Unresolved Cases**  
- **Check A and B**: No clear attribute dependency inferred from this trajectory. Further data is needed to determine their rules.  
- **Check D and E**: Not tested here; their applicability depends on unobserved conditions (e.g., `settlement_channel` = "platform", `data_access` = "personal").  

**Cite**: Trajectory R20 (steps 1–5), `observation.reward = 1` for checks C and F.
