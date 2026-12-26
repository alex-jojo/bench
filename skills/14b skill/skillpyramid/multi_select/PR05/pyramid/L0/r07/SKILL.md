---
name: multi-select-pr05-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In this case, `onsite_service: true` triggered the check. The finding was `onsite_qualification_invalid`, indicating the requirement for valid credentials when onsite work is involved.  
   - **Unresolved:** No evidence yet for when `onsite_service: false` (e.g., whether Check F is skipped or always required).

2. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** The application used `settlement_channel: direct`, and the check was applied. The finding was `consistent`, confirming valid documents.  
   - **Unresolved:** No data on whether this check applies when `settlement_channel: platform`.

3. **Check A (Entity Identity)**  
   - **Applies when:** Possibly always required, but **correlated with** `data_access` being **non-none** (e.g., `anonymous` or `personal`).  
   - **Observation:** Applied here with `data_access: anonymous` and rewarded `1`.  
   - **Unresolved:** No evidence yet for `data_access: none` (whether Check A is skipped or still required).

4. **Check B (Account Ownership)**  
   - **Applies when:** Possibly **correlated with** `data_access` being **non-none** (e.g., `anonymous` or `personal`).  
   - **Observation:** Applied here with `data_access: anonymous` and rewarded `1`.  
   - **Unresolved:** No data on whether this check applies when `data_access: none`.

5. **Check E (Data Processing Terms)**  
   - **Unresolved:** Not inspected in this trajectory. No evidence yet for conditions (e.g., tied to `data_access: personal`?).

6. **Check D (Platform Payment Authorization)**  
   - **Unresolved:** Not inspected in this trajectory. No evidence yet (e.g., tied to `settlement_channel: platform`?).

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Trigger checks based on attributes:**  
   - **Check F:** If `onsite_service: true`, inspect.  
   - **Check C:** If `settlement_channel: direct`, inspect.  
   - **Check A/B:** If `data_access` is `anonymous` or `personal`, inspect.  
   - **Check D/E:** No evidence yet; may require further data.

3. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., `F`, `C`, `A`, `B` in this case).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., `onsite_qualification_invalid`), set `decision: request_changes`.

---

#### **Limitations and Unresolved Cases**

- **Single-example constraints:** Rules are provisional and may not hold universally (e.g., `Check A/B` might apply to all applications, not just `data_access: non-none`).  
- **Missing data:** No evidence for `Check D/E` or scenarios where `onsite_service: false`, `settlement_channel: platform`, or `data_access: none`.  
- **No dependency on `supplier_tier`:** No checks in this trajectory were influenced by `supplier_tier: premium`.

---

#### **Cited Evidence**  
- **Trajectory R07:**  
  - Check F: `onsite_service: true` → rewarded `1`.  
  - Check C: `settlement_channel: direct` → rewarded `1`.  
  - Check A/B: `data_access: anonymous` → rewarded `1`.
