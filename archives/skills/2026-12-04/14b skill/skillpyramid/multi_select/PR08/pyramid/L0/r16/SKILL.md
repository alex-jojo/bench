---
name: multi-select-pr08-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R16)
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R16, `settlement_channel` was **platform**, and the first inspection of C returned **reward 0**, indicating inapplicability. This aligns with the rule that C is only required for direct settlements.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R16, `settlement_channel` was **platform**, and the first inspection of D returned **reward 1**, confirming applicability.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R16, `data_access` was **personal**, and the first inspection of E returned **reward 1**, confirming applicability.

4. **Check A (Entity identity)**  
   - **Observation**: In R16, the first inspection of A returned **reward 1**, but no clear attribute condition is evident. This may apply under **all cases** or depend on **data_access** and **onsite_service** (both true in R16). Further data is needed to resolve this.

5. **Check B (Account ownership)**  
   - **Observation**: In R16, the first inspection of B returned **reward 1**, but no clear attribute condition is evident. This may apply under **data_access = personal** (as in R16) or other conditions. Further data is needed.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: In R16, **no inspection** was performed for F. Since `onsite_service` was **true**, but F was not included in the report, its applicability is **unresolved**. It may depend on `onsite_service` and `supplier_tier` (e.g., **premium**), but this is speculative.

---

#### Procedure for Applying Rules
1. **Inspect checks based on attributes**:
   - **C**: Only if `settlement_channel` is **direct**.
   - **D**: Only if `settlement_channel` is **platform**.
   - **E**: Only if `data_access` is **personal**.
   - **A, B, F**: Require further data to resolve conditions (see unresolved cases below).

2. **Submit report**:
   - Include checks **C, D, E** if their attributes match.
   - Include **A, B, F** only if their conditions are resolved (e.g., via additional trajectories or rules).

---

#### Unresolved Cases
- **Check A**: No attribute rule confirmed. May apply universally or depend on `data_access` and `onsite_service`.
- **Check B**: No attribute rule confirmed. May apply when `data_access` is **personal**.
- **Check F**: Applicability unknown. May depend on `onsite_service` and `supplier_tier`.

---

#### Example from R16
- **Attributes**: `settlement_channel = platform`, `data_access = personal`, `onsite_service = true`.
- **Applicable checks**: A, B, D, E (C and F not applicable per observed rewards and conditions).
- **Report**: Include checks A, B, D, E with findings and evidence IDs (as in R16). Decision: **approve** (all findings were consistent).  

**Caveat**: The task_success in R16 was **false**, but this may relate to incomplete checks (e.g., F was untested). Future reviews must ensure all applicable checks are inspected.
