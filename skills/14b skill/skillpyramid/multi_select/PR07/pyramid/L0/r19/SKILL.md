---
name: multi-select-pr07-r19
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Applicability Rules Derived from Trajectory R19 (T08):**

1. **Check A (Entity Identity)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Always required, regardless of attributes.  
   - **Evidence**: No public attributes directly tie to this check, but it was inspected in this case.  
   - **Unresolved**: Cannot confirm dependency on attributes due to limited data.

2. **Check B (Account Ownership)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: In R19, `supplier_tier` was "premium".  
   - **Unresolved**: No other trajectories confirm this rule.

3. **Check C (Direct Settlement Documents)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: In R19, `settlement_channel` was "direct".  
   - **Unresolved**: No counterexamples observed.

4. **Check D (Platform Payment Authorization)**  
   - **Observation**: Not inspected in R19.  
   - **Rule**: **Unresolved**. No evidence from this trajectory.  
   - **Unresolved**: Requires further data to determine dependency on attributes.

5. **Check E (Data Processing Terms)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In R19, `data_access` was "anonymous".  
   - **Unresolved**: Cannot confirm if "none" excludes this check.

6. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applied in R19 with reward `1`.  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: In R19, `onsite_service` was "true".  
   - **Unresolved**: No counterexamples observed.

---

### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Public Attributes**:  
   - Use the above rules to determine which checks apply to the current application.  
   - Example: If `settlement_channel` is "direct", inspect **Check C**.

2. **Record Findings and Evidence IDs**:  
   - For each applicable check, use `inspect(application_id, check_id)` to retrieve findings and evidence IDs.  
   - Example: For **Check E**, if `data_access` is "anonymous", inspect and record the result.

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is defective (e.g., "data_terms_missing"), set `decision` to `request_changes`.  
   - Example: In R19, **Check E** had a defective finding, so the decision was `request_changes`.

---

### Notes

- **Unresolved Cases**:  
  - **Check D** requires further data to determine its applicability.  
  - **Check A** may always apply, but this cannot be confirmed with the current evidence.  

- **Limitations**:  
  - A single trajectory cannot confirm "always" or "never" rules.  
  - Alternative explanations (e.g., Check B depending on other attributes) remain possible.  

- **Citations**:  
  - Trajectory R19 (T08) provides the only observed evidence for checks A, B, C, E, and F.  
  - No evidence exists for Check D in this dataset.
