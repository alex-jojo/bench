---
name: multi-select-pr07-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observed Conditions from Trajectory R17:**

1. **Check D (Platform payment authorization)**  
   - **Applicable when:** `settlement_channel == "platform"`  
   - **Evidence:** In R17, `settlement_channel` was "platform" and Check D was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is also required for `settlement_channel == "direct"`.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when:** `onsite_service == true`  
   - **Evidence:** In R17, `onsite_service` was true, and Check F was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required when `onsite_service == false`.

3. **Check E (Data processing terms)**  
   - **Applicable when:** `data_access` is not "none" (observed as "anonymous" in R17)  
   - **Evidence:** In R17, `data_access` was "anonymous", and Check E was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required for `data_access == "none"`.

4. **Check B (Account ownership)**  
   - **Applicable when:** `supplier_tier == "premium"` (observed in R17)  
   - **Evidence:** In R17, `supplier_tier` was "premium", and Check B was inspected with a reward of 1.  
   - **Unresolved:** No data on whether this check is required for `supplier_tier == "standard"`.

---

**Procedure for Applying Rules:**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Trigger checks** based on the observed conditions:  
   - **Check D** if `settlement_channel == "platform"`.  
   - **Check F** if `onsite_service == true`.  
   - **Check E** if `data_access != "none"`.  
   - **Check B** if `supplier_tier == "premium"`.

3. **Inspect each applicable check** using the `inspect` tool, collecting `finding` and `evidence_id`.  
4. **Submit report** with all applicable checks and findings. If any finding is "defective", use `request_changes`; otherwise, use `approve`.

---

**Unresolved Cases:**  
- Whether Check D applies to `settlement_channel == "direct"`.  
- Whether Check F applies to `onsite_service == false`.  
- Whether Check E applies to `data_access == "none"`.  
- Whether Check B applies to `supplier_tier == "standard"`.  

These require additional observations to confirm or refute.
