---
name: multi-select-pr09-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**

1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Observation**: In R01, `supplier_tier` was "standard," and the check was applied (reward = 1). No other attributes (e.g., `data_access`) were explicitly tied to this check in the evidence.  
   - **Unresolved**: Whether `supplier_tier == "premium"` would trigger this check is untested.

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Observation**: In R01, `supplier_tier` was "standard," and the check was applied (reward = 1). No other attributes were linked to this check in the evidence.  
   - **Unresolved**: Whether this check applies to "premium" tiers is untested.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R01, `data_access` was "personal," and the check was applied (reward = 1). The presence of terms (`purpose_limitation`, `access_control`, `deletion`) was validated.  
   - **Unresolved**: Whether this check applies when `data_access == "anonymous"` or `"none"` is untested.

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R01, `settlement_channel` was "platform," and the check was **not** applied.  
   - **Unresolved**: Whether this check is required for "platform" channels is untested (but likely **not** required).

5. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R01, `settlement_channel` was "platform," but the check was **not** applied.  
   - **Unresolved**: Whether this check is required for "platform" channels is untested (but may be required).

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R01, `onsite_service` was `false`, and the check was **not** applied.  
   - **Unresolved**: Whether this check applies when `onsite_service == true` is untested.

---

#### **Procedure for Applying Rules**

1. **Identify Application Attributes**:  
   Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.

2. **Map Attributes to Checks**:  
   - If `data_access == "personal"` → Apply **Check E**.  
   - If `supplier_tier == "standard"` → Apply **Checks A and B**.  
   - If `settlement_channel == "direct"` → Apply **Check C**.  
   - If `settlement_channel == "platform"` → Apply **Check D** (untested).  
   - If `onsite_service == true` → Apply **Check F** (untested).  

3. **Inspect and Submit**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect `finding` and `evidence_id` from successful inspections.  
   - Submit a report with all applicable checks and a decision:  
     - **Approve** if all findings are "consistent."  
     - **Request changes** if any finding is "defective."  

---

#### **Key Notes**
- **Unresolved Cases**:  
  - Check D and C for "platform" and "direct" channels, respectively, are untested.  
  - Check F for `onsite_service == true` is untested.  
  - Check A/B for `supplier_tier == "premium"` is untested.  

- **Evidence from R01**:  
  - Confirms that `data_access == "personal"` triggers Check E.  
  - Confirms that `supplier_tier == "standard"` triggers Checks A and B.  
  - Confirms that `onsite_service == false` excludes Check F.  

- **No Assumptions**:  
  - Do not infer rules from check names (e.g., "platform" in Check D does not automatically imply applicability).  
  - Use only the attributes explicitly tied to checks in the evidence.  

--- 

**Citations**:  
- Trajectory R01, Steps 1–4 (Checks A, B, E applied; others untested).
