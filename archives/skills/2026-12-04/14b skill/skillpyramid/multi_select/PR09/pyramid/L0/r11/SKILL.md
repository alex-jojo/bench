---
name: multi-select-pr09-r11
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Established Conditions from Trajectory R11**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when:** `onsite_service` is **true**.  
   - **Observation:** In this case, `onsite_service: true` and the check was applicable (reward = 1).  
   - **Evidence:** Step 2 (reward 1), `evidence_id: V2`.

2. **Check C (Direct Settlement Documents)**  
   - **Not required when:** `settlement_channel` is **platform**.  
   - **Observation:** `settlement_channel: platform` and the check was inapplicable (reward = 0).  
   - **Evidence:** Step 1 (reward 0), `evidence_id: V1`.

3. **Check E (Data Processing Terms)**  
   - **Not required when:** `data_access` is **none**.  
   - **Observation:** `data_access: none` and the check was inapplicable (reward = 0).  
   - **Evidence:** Step 6 (reward 0), `evidence_id: V6`.

---

#### **Unresolved Conditions**
- **Check A (Entity Identity):**  
  - **Observation:** Applicable (reward = 1) when `data_access: none`.  
  - **Unresolved:** No clear attribute rule. Could be always required or tied to other attributes (e.g., `supplier_tier`).

- **Check B (Account Ownership):**  
  - **Observation:** Applicable (reward = 1).  
  - **Unresolved:** No attributes explicitly linked. May depend on `supplier_tier` or other factors.

- **Check D (Platform Payment Authorization):**  
  - **Observation:** Inapplicable (reward = 0) when `settlement_channel: platform`.  
  - **Unresolved:** Could be required for `settlement_channel: direct` or other conditions.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply established rules:**  
   - Include **Check F** if `onsite_service: true`.  
   - Exclude **Check C** if `settlement_channel: platform`.  
   - Exclude **Check E** if `data_access: none`.

3. **For unresolved checks (A, B, D):**  
   - Perform inspections to determine applicability.  
   - Use `inspect()` for each check and record findings/evidence.

4. **Submit report:**  
   - Include only checks with `finding: consistent` or `defective` material.  
   - Use `submit_report()` with findings, evidence IDs, and decision:  
     - `approve` if all applicable checks are consistent.  
     - `request_changes` if any defective findings are present.

---

#### **Notes**
- **Single example limitations:** Rules derived from one trajectory may not generalize.  
- **Material validity ≠ applicability:** A defective material can still earn a reward (e.g., Check C's reward = 0 despite consistent findings).  
- **Preserve alternatives:** Unresolved checks (A, B, D) require further data to confirm conditions.  

**Cite:** Trajectory R11, steps 1–6.
