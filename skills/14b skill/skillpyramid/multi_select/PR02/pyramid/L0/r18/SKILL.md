---
name: multi-select-pr02-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Established from Trajectory R18)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R18, `settlement_channel` was `"direct"`, and the check was applied (reward = 1).  
   - **Evidence**: The check was performed and found consistent with the material (`evidence_id: V2`).  
   - **Unresolved**: No data on whether this check is also required for `settlement_channel: platform`.

2. **Check A: Entity identity**  
   - **Applies when**: ??? (Unresolved).  
   - **Observation**: The check was applied in R18, but no attributes (e.g., `data_access`, `supplier_tier`) were explicitly tied to its applicability.  
   - **Unresolved**: No other trajectories or attributes are available to infer conditions. Could be always required, or depend on `data_access` (e.g., `personal` vs `anonymous`).

3. **Check B: Account ownership**  
   - **Applies when**: ??? (Unresolved).  
   - **Observation**: The check was applied in R18, but no attributes (e.g., `supplier_tier`, `onsite_service`) were linked to its applicability.  
   - **Unresolved**: No data to distinguish between always required, or conditional on `supplier_tier` (e.g., `premium` vs `standard`).

#### **Procedure for Applying Rules**
1. **Inspect Check C** if `settlement_channel` is `"direct"` (confirmed in R18).  
2. **Inspect Checks A and B** if other trajectories or attributes suggest conditions (currently unresolved).  
3. **Submit Report** with findings for all applicable checks.  
   - **Decision**: `approve` if all findings are `"consistent"`; `request_changes` if any finding is `"defective"`.  

#### **Unresolved Cases**
- **Check A and B**: No attributes or trajectories are available to determine their conditions.  
- **Check D, E, F**: Not inspected in R18; applicability unknown.  

#### **Citations**
- Trajectory R18:  
  - Check C applied when `settlement_channel: direct` (step 2, reward = 1).  
  - Checks A and B applied without attribute-based conditions (steps 3 and 1, rewards = 1).  

#### **Limitations**
- A single trajectory cannot confirm always/never rules.  
- Alternative explanations for A and B (e.g., always required) remain plausible.  

---  
**Note**: Use this skill as a starting point; additional trajectories are required to resolve unresolved conditions.
