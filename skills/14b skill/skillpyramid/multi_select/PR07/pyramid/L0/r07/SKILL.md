---
name: multi-select-pr07-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R07)**

1. **Check D: Platform Payment Authorization**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In trajectory R07, the application had `settlement_channel: platform`, and the check was inspected with a reward of 1 (indicating applicability).  
   - **Evidence:** Step 1 of R07: `inspect(D)` returned a finding of "consistent" with reward 1.

2. **Check F: Onsite Staff Credentials**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R07, `onsite_service: true`, and the check was inspected with a reward of 1.  
   - **Evidence:** Step 2 of R07: `inspect(F)` returned a finding of "consistent" with reward 1.

3. **Other Checks (A, B, C, E): Unresolved Conditions**  
   - **Check A (Entity Identity):**  
     - **Observation:** Applied in R07, but no public attribute (e.g., `supplier_tier`, `settlement_region`) directly links to its applicability.  
     - **Unresolved:** No clear dependency on public attributes from this example.  
   - **Check B (Account Ownership):**  
     - **Observation:** Applied in R07, but the mismatch in entity IDs was a material defect, not a rule for applicability.  
     - **Unresolved:** No public attribute explicitly determines its applicability.  
   - **Check C (Direct Settlement Documents):**  
     - **Observation:** Not inspected in R07.  
     - **Unresolved:** No evidence to infer conditions.  
   - **Check E (Data Processing Terms):**  
     - **Observation:** Not inspected in R07.  
     - **Unresolved:** No evidence to infer conditions.

---

#### **Procedure for Applying Rules and Submitting Reports**

1. **Inspect Checks Based on Public Attributes:**  
   - **Check D:** Always inspect if `settlement_channel` is **platform**.  
   - **Check F:** Always inspect if `onsite_service` is **true**.  
   - **Other Checks (A, B, C, E):** No rule inferred from R07; inspect if required by additional context or policy (not determined here).

2. **Report Findings:**  
   - Include only checks with confirmed applicability (e.g., D and F in R07).  
   - For defective findings (e.g., Check B's "account_owner_mismatch"), submit `request_changes`.  
   - Use `submit_report` after all applicable checks are inspected, even if defects are found.

3. **Unresolved Cases:**  
   - **Check A, B, C, E:** Require further examples to determine applicability rules.  
   - **Example Limitation:** A single trajectory (R07) cannot establish always/never rules. Additional data is needed for these checks.

---

#### **Key Notes**
- **Untested Possibilities:**  
  - Checks A, B, C, E may depend on combinations of attributes (e.g., `data_access`, `supplier_tier`) not tested in R07.  
- **Evidence-Ruled-Out Cases:**  
  - None. All checks in R07 were inspected, but only D and F had clear attribute-based applicability.  
- **Preserve Alternative Explanations:**  
  - For unresolved checks, do not assume applicability rules; inspect if policy or context requires it.  

**Cite:** Trajectory R07, steps 1–5.
