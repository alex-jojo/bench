---
name: multi-select-pr11-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applied when `settlement_region` is **domestic** (in this case, `domestic`).  
   - **Unresolved**: No evidence of conditions where this check is *not* required. Could depend on other attributes (e.g., `supplier_tier` or `onsite_service`), but further data is needed.

2. **Check B (Account Ownership)**  
   - **Observations**: Applied when `data_access` is **anonymous** (in this case, `anonymous`).  
   - **Unresolved**: Unclear if this applies only to non-`none` `data_access` values (e.g., `anonymous` or `personal`). No evidence of exclusion for `data_access = "personal"`.

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: Not applied here (`settlement_channel = "platform"`).  
   - **Rule Out**: Required **only when** `settlement_channel = "direct"`.  
   - **Untested**: No evidence of exclusion for `settlement_channel = "platform"`.

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: Applied when `settlement_channel = "platform"` (in this case).  
   - **Confirmed**: Required **exclusively** when `settlement_channel = "platform"`.

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applied when `data_access = "anonymous"` (in this case).  
   - **Unresolved**: Likely required for non-`none` `data_access` values (`anonymous` or `personal`), but this needs confirmation.

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: Not applied here (`onsite_service = false`).  
   - **Rule Out**: Required **only when** `onsite_service = true`.  
   - **Untested**: No evidence of exclusion for `onsite_service = false`.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Check Applicability**:
   - **Check A**: Apply if `settlement_region = "domestic"` (provisional).
   - **Check B**: Apply if `data_access ≠ "none"` (provisional).
   - **Check C**: Apply if `settlement_channel = "direct"`.
   - **Check D**: Apply if `settlement_channel = "platform"`.
   - **Check E**: Apply if `data_access ≠ "none"` (provisional).
   - **Check F**: Apply if `onsite_service = true`.
3. **Inspect and Report**:
   - Use `inspect()` for each applicable check.
   - Submit a report with findings and evidence IDs. If any finding is defective (e.g., `subject_identity_mismatch`), use `request_changes`.

---

#### **Limitations and Unresolved Cases**
- **Single Example Bias**: Only one trajectory is available, so rules for A, B, and E remain provisional.
- **No Evidence of Exclusions**: For example, whether `data_access = "personal"` triggers B or E is untested.
- **No Data on `supplier_tier`**: The role of `supplier_tier` (e.g., "premium") in check applicability is unknown.

---

#### **Example Application (From Trajectory R10)**
- **Attributes**:  
  - `settlement_region = "domestic"`  
  - `settlement_channel = "platform"`  
  - `data_access = "anonymous"`  
  - `onsite_service = false`  
  - `supplier_tier = "premium"`  
- **Applicable Checks**: A, B, D, E.  
- **Report**: Include findings for these checks. If any are defective (e.g., A's `subject_identity_mismatch`), decide `request_changes`.  

---

#### **Final Notes**
- **Do Not Assume**: A single example cannot confirm or refute general rules (e.g., A may or may not apply to all `settlement_region = "domestic"` cases).  
- **Preserve Alternatives**: Maintain open possibilities for attributes not tested (e.g., `data_access = "personal"`).  
- **Budget Constraints**: Use the 12-call limit to inspect all applicable checks and submit the report.
