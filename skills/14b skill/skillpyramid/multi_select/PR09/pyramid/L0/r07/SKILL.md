---
name: multi-select-pr09-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**
1. **Check E (Data processing terms):**  
   - **Observation:** Applicability is **not required** when `data_access` is `"none"` (reward 0 in this case).  
   - **Evidence:** In this trajectory, `data_access` was `"none"`, and the first inspection of Check E returned a reward of 0.  
   - **Unresolved:** Whether Check E applies when `data_access` is `"personal"` or `"anonymous"` is untested here.  

2. **Check F (Onsite staff credentials):**  
   - **Observation:** Applicability is **required** when `onsite_service` is `true` (reward 1 in this case).  
   - **Evidence:** `onsite_service` was `true` here, and the first inspection of Check F returned a reward of 1.  
   - **Unresolved:** No other conditions (e.g., `supplier_tier`) were tested for this check.  

3. **Check B (Account ownership):**  
   - **Observation:** Applicability is **required** here (reward 1).  
   - **Evidence:** The first inspection of Check B returned a reward of 1, but no attributes were explicitly tied to its applicability (e.g., `supplier_tier` or `settlement_region`).  
   - **Unresolved:** The rule for Check B is unclear. It may depend on attributes not tested here (e.g., presence of an account owner).  

4. **Check C (Direct settlement documents):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Evidence:** `settlement_channel` was `"platform"`, which may rule out Check C (as it applies to `"direct"` settlements).  
   - **Unresolved:** Whether `settlement_channel` directly determines Check C’s applicability is unconfirmed.  

5. **Check D (Platform payment authorization):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Evidence:** `settlement_channel` was `"platform"`, which may imply Check D is required (as it applies to platform settlements).  
   - **Unresolved:** No inspection was performed, so applicability is unknown.  

6. **Check A (Entity identity):**  
   - **Observation:** **Not tested** in this trajectory.  
   - **Unresolved:** No evidence connects `supplier_name` or other attributes to Check A’s applicability.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes:**  
   - For **Check E**, inspect only if `data_access` is `"personal"` or `"anonymous"`.  
   - For **Check F**, inspect if `onsite_service` is `true`.  
   - For **Check D**, inspect if `settlement_channel` is `"platform"`.  
   - For **Check C**, inspect if `settlement_channel` is `"direct"`.  
   - For **Check B** and **Check A**, no clear attribute rules are established; inspect if required by other context (e.g., account owner data presence).  

2. **Report Findings:**  
   - Include only checks with confirmed applicability (e.g., Check F in this case).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: "V2"` for Check F).  
   - Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Key Notes**
- **No single trajectory establishes universal rules.** For example, Check E’s applicability depends on `data_access`, but this is provisional.  
- **Untested possibilities:** Check D and Check C may apply based on `settlement_channel`, but this requires further validation.  
- **Material defects** (e.g., inconsistent findings) do not override applicability rules.  

**Trajectory Reference:** R07 (steps 1–4, reward annotations).
