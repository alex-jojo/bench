---
name: multi-select-pr07-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**

1. **Check A (Entity Identity):**  
   - **Applies when:** The applicant's name matches the credential name.  
   - **Observation:** In R01, `supplier_name` ("S1") matched the credential name ("S1").  
   - **Unresolved:** No evidence of when this check is *not* required. Could depend on other attributes (e.g., `supplier_tier`), but no data to confirm.  

2. **Check B (Account Ownership):**  
   - **Applies when:** The applicant's entity ID matches the account owner's entity ID.  
   - **Observation:** In R01, both IDs were "U1".  
   - **Unresolved:** No data on scenarios where this check is inapplicable. Could be tied to `supplier_tier` or `data_access`, but unconfirmed.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R01, `settlement_channel` was "direct", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

4. **Check D (Platform Payment Authorization):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `settlement_channel` is **direct** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `settlement_channel` is **platform**.  

5. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R01, `data_access` was "personal", and the check passed.  
   - **Evidence:** This is the only confirmed condition for this check.  

6. **Check F (Onsite Staff Credentials):**  
   - **Unresolved:** Not inspected in R01. Likely inapplicable when `onsite_service` is **false** (as in R01), but unconfirmed.  
   - **Untested possibility:** May apply when `onsite_service` is **true**.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - Use `inspect` for **C** (if `settlement_channel` is direct), **E** (if `data_access` is personal), and others if attributes align with unresolved conditions.  
   - Skip **D** and **F** if `settlement_channel` is direct or `onsite_service` is false, respectively, but confirm with inspection if required.  

2. **Submit report:**  
   - Include findings from applicable checks (e.g., **A, B, C, E** in R01).  
   - Use `submit_report` with `decision: "approve"` if all findings are "consistent".  

---

#### **Limitations and Unresolved Cases**
- **Single-trajectory bias:** Rules are provisional; additional data is needed to confirm conditions for **A, B, D, F**.  
- **No evidence for "never" rules:** For example, **D** might be required in other scenarios (e.g., `settlement_channel` = "platform"), but this is untested.  
- **Material validity vs. applicability:** A defective material (e.g., invalid document) can still earn a reward, but does not determine applicability.  

**Cite:** Trajectory R01 (steps 1–5) confirms **C** and **E** rules. Other checks require further data.
