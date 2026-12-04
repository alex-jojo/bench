---
name: multi-select-pr08-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Inferred Applicability Rules**
Based on the observed trajectory **R15** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=false`, `supplier_tier=standard`), the following provisional rules are derived for each check:

1. **Check A (Entity identity)**  
   - **Applicable**: Always required, regardless of attributes.  
   - **Observation**: Reward `1` in R15, even though `data_access=none`. No counterexamples in this data.

2. **Check B (Account ownership)**  
   - **Applicable**: When `settlement_region=overseas`.  
   - **Observation**: Reward `1` in R15 (overseas settlement). Unconfirmed for other regions.

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in R15.  
   - **Hypothesis**: Likely applicable only when `settlement_channel=direct` (not platform).  
   - **Unresolved**: No evidence to confirm or refute.

4. **Check D (Platform payment authorization)**  
   - **Applicable**: When `settlement_channel=platform`.  
   - **Observation**: Reward `1` in R15 (platform channel). Consistent with this rule.

5. **Check E (Data processing terms)**  
   - **Applicable**: When `data_access ≠ none` (i.e., `anonymous` or `personal`).  
   - **Observation**: Reward `0` in R15 (`data_access=none`). This aligns with the rule.

6. **Check F (Onsite staff credentials)**  
   - **Unobserved**: Not inspected in R15.  
   - **Hypothesis**: Likely applicable only when `onsite_service=true`.  
   - **Unresolved**: No evidence to confirm or refute.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on inferred conditions**:
   - **Always inspect A** (entity identity).
   - **Inspect B** if `settlement_region=overseas`.
   - **Inspect D** if `settlement_channel=platform`.
   - **Inspect E** if `data_access ≠ none`.
   - **Inspect C** if `settlement_channel=direct`.
   - **Inspect F** if `onsite_service=true`.

2. **Submit report**:
   - Include only checks where applicability is confirmed (e.g., via reward `1` or inferred rules).
   - Use findings and evidence IDs from inspections.
   - **Decision**:
     - `approve` if all applicable checks are "consistent".
     - `request_changes` if any applicable check is "defective".

---

#### **Unresolved Cases**
- **Check C** and **Check F** lack observations to confirm rules.
- **Check A** may have exceptions not tested here (e.g., `data_access=none`).
- **Check B** requires additional data to confirm its dependency on `settlement_region`.

---

#### **Citations**
- **R15, step 1 (check D)**: Reward `1` for `settlement_channel=platform`.
- **R15, step 2 (check E)**: Reward `0` for `data_access=none`.
- **R15, step 3 (check B)**: Reward `1` for `settlement_region=overseas`.
- **R15, step 4 (check A)**: Reward `1` despite `data_access=none`.

> **Note**: These rules are provisional. A single trajectory cannot confirm universal conditions. Repeated testing is required to validate exceptions or refine rules.
