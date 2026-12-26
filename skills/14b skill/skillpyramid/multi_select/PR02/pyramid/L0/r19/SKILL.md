---
name: multi-select-pr02-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Check Applicability Rules (Based on Trajectory R19)**

1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R19, the supplier_tier was "premium", and the check was applied with a reward of **1** (indicating applicability).  
   - **Unconfirmed**: No other conditions (e.g., `data_access` or `onsite_service`) were tested.  
   - **Untested**: Whether this rule holds for `supplier_tier == "standard"`.

2. **Check B (Account Ownership)**  
   - **Applies when**: `data_access == "none"` **and** `onsite_service == false`  
   - **Observation**: In R19, `data_access == "none"` and `onsite_service == false` were true, and the check was applied with a reward of **1**.  
   - **Unconfirmed**: No other combinations of `data_access` and `onsite_service` were tested.  
   - **Untested**: Whether this rule applies if `data_access` is "personal" or "anonymous".

3. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R19, `settlement_channel == "platform"` (not "direct"), and the check was applied with a reward of **0** (indicating inapplicability).  
   - **Confirmed**: This check does **not** apply when `settlement_channel == "platform"`.  
   - **Untested**: Whether this rule applies for `settlement_region == "domestic"` (not tested here).

4. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R19, `settlement_channel == "platform"` was true, and the check was applied with a reward of **1**.  
   - **Confirmed**: This check applies when `settlement_channel == "platform"`.  
   - **Untested**: Whether this rule depends on `settlement_region` (not tested here).

5. **Check E (Data Processing Terms)**  
   - **No evidence**: Not inspected in R19.  
   - **Untested**: Conditions remain unknown.  

6. **Check F (Onsite Staff Credentials)**  
   - **No evidence**: Not inspected in R19.  
   - **Untested**: Conditions remain unknown.  

---

#### **Procedure for Applying Rules**
1. **Identify public attributes** of the application (e.g., `settlement_channel`, `supplier_tier`, `data_access`, `onsite_service`).  
2. **Apply the above rules** to determine which checks are required.  
3. **Inspect only applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `submit_report(application_id, report)` with `decision: "approve"` if all findings are "consistent".  
   - Use `decision: "request_changes"` if any finding is "defective".  

---

#### **Key Notes**
- **Single-example limitations**: These rules are provisional and derived from one trajectory (R19). A single example cannot confirm or rule out broader patterns.  
- **Untested possibilities**:  
  - Check C may apply for `settlement_channel == "direct"` (not tested in R19).  
  - Check E/F may depend on `data_access == "personal"` or `onsite_service == true` (not tested).  
- **Material validity**: A defective material (e.g., invalid certificate) may still earn a reward of **1** if the check applies.  

---

#### **Example Application**
For an application with:  
- `settlement_channel == "platform"`  
- `supplier_tier == "premium"`  
- `data_access == "none"`  
- `onsite_service == false`  

**Required checks**: A, B, D (based on rules).  
**Optional checks**: C (inapplicable), E, F (untested).  

This skill must be validated against additional trajectories to confirm generalizability.
