---
name: multi-select-pr04-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
From the provided trajectory **R15**, the following checks are confirmed to apply based on the observed attributes and successful inspections:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In this case, `settlement_channel` was "direct," and the check was performed with a "consistent" finding.  
   - **Evidence**: `observation.reward = 1` for the first valid inspection of **C**.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: Here, `data_access` was "personal," and the check was performed with a "consistent" finding.  
   - **Evidence**: `observation.reward = 1` for the first valid inspection of **E**.

3. **Check B (Account ownership)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: This check was performed and passed, and `data_access` was "personal" in this case.  
   - **Note**: While the attribute `data_access` is strongly correlated here, this is not definitively confirmed without additional examples where `data_access` is "anonymous" or "none" and the check is skipped.

4. **Check A (Entity identity)**  
   - **Applies when**: **Unclear**.  
   - **Observation**: The check was performed, but no attributes directly correlate to its purpose (e.g., entity name matching). This may be a fixed requirement, but the policy allows checks to depend on up to two attributes. No evidence links this check to any specific attribute in this case.

---

#### **Untested Possibilities**
1. **Check D (Platform payment authorization)**  
   - **Possibly inapplicable when**: `settlement_channel` is **direct**.  
   - **Observation**: This check was **not performed** in the trajectory, and `settlement_channel` was "direct." However, this is an **untested possibility**—the check may still be required under other conditions (e.g., if `settlement_region` is "overseas").  
   - **Note**: A single trajectory cannot rule out applicability for other combinations of attributes.

2. **Check F (Onsite staff credentials)**  
   - **Possibly inapplicable when**: `onsite_service` is **true**.  
   - **Observation**: This check was **not performed** in the trajectory, even though `onsite_service` was "true." This could indicate that the check is not required for this attribute alone, but **no definitive rule** can be inferred without further data.

---

#### **Unresolved Cases**
- **Check A**: No attributes clearly correlate to its applicability. Requires more data to determine if it is always required or conditional.
- **Check B**: While `data_access` is "personal" in this case, it is unclear if this is the sole condition for applicability.
- **Check F**: The absence of this check when `onsite_service` is "true" does not confirm inapplicability, as the policy allows for checks to depend on up to two attributes (e.g., `onsite_service` and `supplier_tier`).

---

#### **Procedure for Applying the Rules**
1. **Inspect checks based on attributes**:  
   - For **C**, inspect if `settlement_channel` is "direct."  
   - For **E**, inspect if `data_access` is "personal."  
   - For **B**, inspect if `data_access` is "personal" (tentative rule).  
2. **Skip checks with no attribute match**:  
   - **D** may be skipped if `settlement_channel` is "direct."  
   - **F** may be skipped if `onsite_service` is "true" (tentative rule).  
3. **Submit report**: Include findings for all applicable checks. If any finding is "defective," use `decision: "request_changes"`.

---

#### **Caveats**
- **Single-episode limitations**: No rule can be generalized as "always" or "never" required based on this trajectory alone.  
- **Alternative explanations**: For example, **Check B** might depend on both `data_access` and `supplier_tier` (e.g., "personal" + "premium").  
- **Preserve untested cases**: **Check D** and **F** require further validation in other trajectories.
