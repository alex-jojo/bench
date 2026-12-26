---
name: multi-select-pr09-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observed Trajectory R17)**

1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: Applied in R17 where `settlement_region` was `domestic`.  
   - **Unresolved**: No evidence for other conditions (e.g., `overseas`).  

2. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Applied in R17 regardless of `supplier_tier` (`standard`).  
   - **Unresolved**: Cannot confirm if conditional on other attributes (e.g., `supplier_tier`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: Not applied in R17 (`settlement_channel` was `platform`).  
   - **Unresolved**: No evidence for `platform` or `domestic` scenarios.  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: Applied in R17 where `settlement_channel` was `platform`.  
   - **Unresolved**: No evidence for `direct` or `domestic` scenarios.  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Not applied in R17 (`data_access` was `anonymous`).  
   - **Unresolved**: No evidence for `anonymous` or `standard` tiers.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Not applied in R17 (`onsite_service` was `false`).  
   - **Unresolved**: No evidence for `true` or `premium` tiers.  

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Review Application Attributes**  
   - Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

2. **Select Applicable Checks**  
   - Use the above rules to determine which checks apply based on the attributes.  
   - Example: If `settlement_channel` is `platform`, include **Check D**.  

3. **Inspect and Collect Evidence**  
   - Call `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from successful inspections.  

4. **Submit Report**  
   - Use `submit_report` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` (only for applicable checks).  
     - `decision`: `approve` if all applicable checks are `consistent`; `request_changes` if any finding is defective.  

---

#### **Key Notes**  
- **Untested Possibilities**:  
  - Check B may depend on `supplier_tier` (e.g., required only for `premium`).  
  - Check E may apply to `personal` data access, but this is unconfirmed.  
- **Ruled Out**:  
  - Check C is not required for `platform` or `domestic` scenarios (based on R17).  
  - Check F is not required when `onsite_service` is `false` (as in R17).  
- **Limitations**:  
  - Single example (R17) cannot confirm always/never rules.  
  - Attributes like `supplier_tier` may influence checks not yet observed.  

**Cite**: Trajectory R17 (steps 1–4) for observed conditions and check applicability.
