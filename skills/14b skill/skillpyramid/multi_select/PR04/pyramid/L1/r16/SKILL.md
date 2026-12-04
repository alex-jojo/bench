---
name: multi-select-pr04-r16
description: |
  Provisional Skill for Supplier Review Checks with Reused Applicability Logic
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on R16 Trajectory)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (as in R16).  
   - **Evidence**: Reward `1` for first inspection of A in R16 (supplier_tier: premium).  
   - **Unresolved**: Not tested for `supplier_tier: standard`.  
   - **Possibility**: Required if `supplier_tier` is **premium**.  

2. **Check B (Account ownership)**  
   - **Observations**: Applied when `supplier_tier` is **premium** (R16).  
   - **Evidence**: Reward `1` for first inspection of B in R16 (supplier_tier: premium).  
   - **Unresolved**: Not tested for `supplier_tier: standard`.  
   - **Possibility**: Required if `supplier_tier` is **premium**.  

3. **Check C (Direct settlement documents)**  
   - **Observations**: Not inspected in R16 (settlement_channel: platform).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `settlement_channel` is **direct** (not tested).  

4. **Check D (Platform payment authorization)**  
   - **Observations**: Not inspected in R16 (settlement_channel: platform).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `settlement_channel` is **platform** (not tested).  

5. **Check E (Data processing terms)**  
   - **Observations**: Applied when `data_access` is **anonymous** (R16).  
   - **Evidence**: Reward `1` for first inspection of E in R16 (data_access: anonymous).  
   - **Unresolved**: Not tested for `data_access: personal` or `none`.  
   - **Possibility**: Required if `data_access` is **anonymous** or **personal**.  

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Not inspected in R16 (`onsite_service: false`).  
   - **Evidence**: No reward or inspection recorded.  
   - **Unresolved**: Not tested.  
   - **Possibility**: May apply if `onsite_service` is **true** (not tested).  

---

#### **Procedure for Applying Rules**
1. **Identify Public Attributes**: Use `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`, and `settlement_region` from the application profile.  
2. **Determine Applicable Checks**:  
   [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable check IDs]  
3. **Inspect and Report**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Submit a report with findings and evidence IDs.  
   - Use `submit_report` with `decision: approve` if all findings are **consistent**; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **A & B**: Rule not tested for `supplier_tier: standard`.  
- **C & D**: No evidence for `settlement_channel: direct` or `platform`.  
- **F**: Rule not tested for `onsite_service: true`.  
- **E**: Rule not tested for `data_access: personal` or `none`.  

> **Note**: A single trajectory cannot confirm universal rules. Additional data is needed to validate or refine these provisional conditions.
