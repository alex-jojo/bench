---
name: multi-select-pr01-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R09** (application **P1**), the following checks were observed to apply under specific conditions. Where conditions are unresolved, further data is required.

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In **R09**, `settlement_channel` was **platform**, and the reward was **0**, indicating inapplicability. This implies the check is only required for **direct** settlements.  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In **R09**, `settlement_channel` was **platform**, and the reward was **1**. This suggests the check is required for platform-based settlements.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In **R09**, `data_access` was **personal**, and the reward was **1**. The check was applied, and the finding was consistent.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In **R09**, `onsite_service` was **true**, and the reward was **1**. This confirms the check is required when onsite services are provided.  

5. **Check A (Entity identity)**  
   - **Unresolved condition**: The check was applied in **R09**, but no clear attribute dependency was identified. Possible candidates include `supplier_tier` (premium) or `data_access` (personal), but further data is needed to confirm.  

6. **Check B (Account ownership)**  
   - **Unresolved condition**: The check was applied in **R09**, but no attribute dependency could be determined. It may be required for all applications or tied to `data_access` (personal), but this remains speculative.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select checks** based on the rules above:  
   - **Always apply**:  
     - **Check D** if `settlement_channel` is **platform**.  
     - **Check F** if `onsite_service` is **true**.  
     - **Check E** if `data_access` is **personal**.  
     - **Check C** if `settlement_channel` is **direct**.  
   - **Unresolved checks**:  
     - **Check A** and **B** are applied in this example but require further validation.  

3. **Inspect and report**:  
   - Use `inspect()` for each applicable check.  
   - Include findings and evidence IDs from successful inspections.  
   - Submit a report with `submit_report()` using only applicable checks.  

---

#### **Unresolved Cases**
- **Check A** and **B** require additional data to confirm their dependency on attributes.  
- **Check C** and **D** are mutually exclusive based on `settlement_channel`.  
- **Check E** and **F** are conditionally required based on `data_access` and `onsite_service`, respectively.  

**Cite**: Trajectory **R09** (steps 1–6) provides the basis for confirmed rules. Unresolved conditions for **A** and **B** remain untested.
