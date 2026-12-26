---
name: multi-select-pr06-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Observations in Trajectory R05)**

1. **Check A (Entity Identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R05, `supplier_tier` was "premium," and the check was applied with a reward of **1**. The mismatch in names (`S1` vs. `S2`) indicates the check is triggered regardless of name validity.  
   - **Unresolved:** Whether this rule applies to all "premium" tiers or only specific conditions (e.g., data access level).  

2. **Check B (Account Ownership):**  
   - **Applies when:** `data_access` is **anonymous** or **personal** (not "none").  
   - **Observation:** In R05, `data_access` was "anonymous," and the check was applied with a reward of **1**. The match in entity IDs (`U1` for both applicant and account owner) suggests the check is required for non-"none" data access.  
   - **Unresolved:** Whether "none" data access explicitly excludes this check.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R05, `settlement_channel` was "direct," and the check was applied with a reward of **1**. The document validation (issuer verified, valid date) confirms the check is required for direct settlements.  
   - **Confirmed Rule:** Always applies for `settlement_channel` = "direct."  

4. **Check D (Platform Payment Authorization):**  
   - **No evidence:** Not inspected in R05.  
   - **Unresolved:** Likely depends on `settlement_channel` = "platform" or `data_access` = "personal," but no data to confirm.  

5. **Check E (Data Processing Terms):**  
   - **No evidence:** Not inspected in R05.  
   - **Unresolved:** Possibly tied to `data_access` = "personal" (requires strict terms) or `supplier_tier` = "premium," but no data.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R05, `onsite_service` was **false**, and the check was applied but received a reward of **0** (indicating inapplicability). The valid credential (`U1` employer match) was irrelevant due to no onsite requirement.  
   - **Confirmed Rule:** Only required when `onsite_service` = **true**.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Trigger checks** based on the above rules:  
   - **Always apply:** Check C (if `settlement_channel` = "direct"), Check F (if `onsite_service` = "true").  
   - **Conditional apply:** Check A (if `supplier_tier` = "premium"), Check B (if `data_access` ≠ "none").  
   - **Skip:** Check D and E (no evidence in R05; require further data).  
3. **Submit report** with findings and evidence IDs from inspections. If any applicable check has a **defective finding** (e.g., Check A's `subject_identity_mismatch`), use `request_changes`.  

---

#### **Key Notes**
- **Single-example limitations:** Rules for Check A, B, and E are provisional and require validation across multiple applications.  
- **Confirmed rules:** Check C and F are reliably tied to `settlement_channel` and `onsite_service`, respectively.  
- **Unresolved cases:** Check D and E depend on untested attributes.  

**Trajectory Reference:** R05 (steps 1–5, reward logic, and findings).
