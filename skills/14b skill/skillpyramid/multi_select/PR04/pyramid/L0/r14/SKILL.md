---
name: multi-select-pr04-r14
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Applicability Rules Based on Observations (Trajectory R14):**

1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** Applied for this application (`settlement_channel: platform`).  
   - **Evidence:** `reward == 1` for first inspection.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** Applied for this application (`onsite_service: true`).  
   - **Evidence:** `reward == 1` for first inspection.  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"` or `data_access == "anonymous"`  
   - **Observation:** Applied for this application (`data_access: personal`).  
   - **Evidence:** `reward == 1` for first inspection.  

4. **Check B (Account ownership)**  
   - **Applies when:** Always required (tentative).  
   - **Observation:** Applied for this application (`supplier_tier: premium`).  
   - **Unresolved:** No data on whether it applies to `supplier_tier == "standard"`.  

5. **Check A (Entity identity)**  
   - **Applies when:** Always required (tentative).  
   - **Observation:** Applied for this application.  
   - **Unresolved:** No attributes explicitly tied to this check in the record.  

6. **Check C (Direct settlement documents)**  
   - **Does not apply when:** `settlement_channel == "platform"`  
   - **Observation:** Not inspected in this application (`settlement_channel: platform`).  
   - **Untested possibility:** May apply if `settlement_channel == "direct"`.  

---

**Procedure for Applying Rules and Submitting Reports:**

1. **Inspect checks based on public attributes:**  
   - Use `inspect` for checks D, E, F, A, and B (always required unless unresolved).  
   - Skip check C if `settlement_channel == "platform"`.  

2. **Report findings:**  
   - Include all applicable checks with their `finding` and `evidence_id`.  
   - Use `decision: "request_changes"` if any finding is defective (e.g., `account_owner_mismatch`).  

3. **Handle unresolved cases:**  
   - For checks A and B, assume applicability unless contradicted by future evidence.  
   - For check C, inspect only if `settlement_channel == "direct"`.  

---

**Unresolved Conditions:**  
- Check A: No attributes explicitly tied to its applicability.  
- Check B: Unclear if required for `supplier_tier == "standard"`.  
- Check C: Untested for `settlement_channel == "direct"`.  

**Citations:**  
- Trajectory R14, steps 1–5 (applied checks), step 6 (report submission).
