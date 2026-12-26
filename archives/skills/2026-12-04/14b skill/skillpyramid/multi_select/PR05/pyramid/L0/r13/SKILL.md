---
name: multi-select-pr05-r13
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicable Rules from Observed Trajectory (R13)**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R13, `settlement_channel` was `"platform"`, and the first valid inspection of Check D returned `reward: 1`, confirming applicability.  
   - **Finding**: If `authorized_entity_id` matches `applicant_entity_id` and `signature_verified` is true, the finding is `"consistent"`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R13 (`reward: 1`), but no attribute conditions are evident from this single example.  
   - **Unresolved**: Requires further data to determine dependency (e.g., on `supplier_tier`, `data_access`, or other attributes).

3. **Check A (Entity identity)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Applied in R13 (`reward: 1`) despite `data_access == "anonymous"` and `supplier_tier == "standard"`.  
   - **Finding**: Mismatch between `applicant_name` and `credential_name` results in `"subject_identity_mismatch"`.

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Ruled out**:  
  - **Check C (Direct settlement documents)**: Not inspected in R13. No evidence to confirm applicability.  
  - **Check E (Data processing terms)**: Not inspected. No dependency on `data_access` (e.g., `"personal"`) is confirmed.  
  - **Check F (Onsite staff credentials)**: Not inspected. No link to `onsite_service == false` is established.  

- **Untested**:  
  - Whether Check B depends on `supplier_tier` or `data_access`.  
  - Whether Check E is required for `data_access == "personal"`.  
  - Whether Check F is required for `onsite_service == true`.

#### **Procedure for New Applications**
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check A** unconditionally.  
3. **Inspect Check B** (no attribute rule yet; apply based on organizational policy).  
4. **Skip Checks C, E, F** unless attributes suggest dependency (e.g., `data_access == "personal"` for E, `onsite_service == true` for F).  
5. **Submit report** with findings for applicable checks. Use `request_changes` if any finding is defective (e.g., Check A mismatch).  

#### **Caveats**
- A single trajectory cannot confirm rules for Checks B, C, E, or F.  
- Do not assume Check B is always required; further data is needed.  
- Use `inspect` for all checks if attributes are ambiguous (e.g., `data_access == "anonymous"` might still require Check E).  

**Cited Trajectory**: R13 (steps 1–4).
