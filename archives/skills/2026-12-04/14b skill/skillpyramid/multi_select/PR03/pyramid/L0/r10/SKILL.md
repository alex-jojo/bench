---
name: multi-select-pr03-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R10**
1. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Evidence:** In R10, `data_access` was "anonymous," and the check was applicable (`reward=1`). The check failed due to missing deletion terms, but the applicability was confirmed.  
   - **Untested possibility:** Whether `data_access="none"` would make this check inapplicable (no evidence to confirm).  

2. **Check F (Onsite staff credentials):**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence:** In R10, `onsite_service` was true, and the check was applicable (`reward=1`).  
   - **Untested possibility:** Whether `onsite_service=false` would make this check inapplicable (no evidence to confirm).  

3. **Check A (Entity identity) and B (Account ownership):**  
   - **No clear dependency on public attributes** in this trajectory. Both checks were applied and marked as applicable (`reward=1`), but their conditions are **unresolved** due to limited data.  
   - **Untested possibility:** These checks may be required by default or depend on other attributes (e.g., `supplier_tier`).  

4. **Check C (Direct settlement documents) and D (Platform payment authorization):**  
   - **No evidence** in this trajectory to determine their applicability rules.  
   - **Untested possibility:** These checks may depend on `settlement_region` or `settlement_channel` (e.g., `settlement_channel="direct"` for C, `settlement_channel="platform"` for D).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - **Check E:** If `data_access` is "anonymous" or "personal," inspect.  
   - **Check F:** If `onsite_service` is true, inspect.  
   - **Check A/B:** Inspect unconditionally (until more data clarifies dependencies).  
   - **Check C/D:** Inspect if `settlement_channel` matches "direct" (C) or "platform" (D), but this is speculative.  

2. **Submit report:**  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any required check has a defective finding (e.g., Check E in R10).  

---

#### **Unresolved Cases**
- **Check A/B:** Dependency on attributes (e.g., `supplier_tier`) is unknown.  
- **Check C/D:** Conditions not tested in this trajectory.  
- **General:** A single example cannot confirm "always" or "never" rules.  

**Cite:** Trajectory R10 (steps 1–4), where checks E and F were confirmed applicable based on `data_access` and `onsite_service`.
