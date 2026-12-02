---
name: multi-select-pr03-r10
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Supported Rules for Check Applicability:**

1. **Check A (Entity identity):**  
   - **Applicability:** Required if `settlement_region` is **domestic**.  
   - **Observation:** Applied in trajectory R10 (step 2) where `settlement_region` was domestic.  
   - **Finding:** Consistent (applicant name matched credential).  

2. **Check B (Account ownership):**  
   - **Applicability:** Required if `settlement_channel` is **direct**.  
   - **Observation:** Applied in trajectory R10 (step 3) where `settlement_channel` was direct.  
   - **Finding:** Consistent (entity IDs matched).  

3. **Check F (Onsite staff credentials):**  
   - **Applicability:** Required if `onsite_service` is **true**.  
   - **Observation:** Applied in trajectory R10 (step 4) where `onsite_service` was true.  
   - **Finding:** Consistent (employer and qualification valid).  

4. **Check E (Data processing terms):**  
   - **Applicability:** Required if `data_access` is **anonymous** **and** `supplier_tier` is **premium**.  
   - **Observation:** Applied in trajectory R10 (step 1) where both conditions were met.  
   - **Finding:** Defective (missing purpose limitation/access control terms).  

**Unresolved Cases:**  
- **Check C (Direct settlement documents):**  
  - **Possibility:** May depend on `settlement_region` and `settlement_channel` (e.g., domestic + direct).  
  - **Evidence:** No observations in R10.  
  - **Status:** Untested; could require further analysis.  

- **Check D (Platform payment authorization):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., platform).  
  - **Evidence:** No observations in R10.  
  - **Status:** Untested; could require further analysis.  

**Procedure for Applying Rules:**  
1. **Determine Applicability:**  
   - For each check, evaluate the combination of attributes (up to two) per the rules above.  
   - Example: If `settlement_region` is **domestic**, inspect Check A.  

2. **Inspect Applicable Checks:**  
   - Use `inspect(application_id, check_id)` for all applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report:**  
   - Use `submit_report(application_id, report)` with:  
     - **Checks:** Only those with a valid finding (e.g., Check E’s defective finding triggers `request_changes`).  
     - **Decision:** `approve` if all findings are consistent; `request_changes` if any findings are defective.  

**Key Constraints:**  
- A single example (e.g., R10) cannot establish an "always" or "never" rule.  
- Material defects (e.g., Check E’s missing terms) do not invalidate applicability but affect the decision.  
- Repeated inspections or zero-reward calls do not confirm inapplicability unless observed in the first valid inspection.  

**Citations:**  
- Trajectory R10 (steps 1–5) confirms applicability for Checks A, B, E, and F.  
- No evidence rules out other combinations (e.g., Check E might also apply to `data_access=personal` if paired with another attribute).  

**Final Decision Logic:**  
- If any applicable check has a defective finding (e.g., Check E’s `data_terms_missing`), submit `request_changes`.  
- If all applicable checks are consistent, submit `approve`.  

This skill is valid for the observed conditions in R10 but requires further testing for unresolved cases (Checks C and D).
