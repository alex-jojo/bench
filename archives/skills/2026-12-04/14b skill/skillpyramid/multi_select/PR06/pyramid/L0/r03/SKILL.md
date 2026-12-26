---
name: multi-select-pr06-r03
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Derived from Trajectory R03**

1. **Check C (Direct settlement documents)**  
   - **Applicable if**: `settlement_channel` is **direct**.  
   - **Evidence**: In R03, `settlement_channel` was **platform**, and the reward for Check C was **0**, indicating inapplicability. This aligns with the assumption that direct settlement documents are only required for `direct` channels.

2. **Check D (Platform payment authorization)**  
   - **Applicable if**: `settlement_channel` is **platform**.  
   - **Evidence**: In R03, `settlement_channel` was **platform**, and the reward for Check D was **1**, confirming applicability. This suggests the check is triggered when payments are processed via a platform.

3. **Check F (Onsite staff credentials)**  
   - **Applicable if**: `onsite_service` is **true**.  
   - **Evidence**: In R03, `onsite_service` was **false**, and the reward for Check F was **0**, indicating inapplicability. This implies the check is only required when onsite services are provided.

4. **Check E (Data processing terms)**  
   - **Applicable if**: `data_access` is **personal**.  
   - **Evidence**: In R03, `data_access` was **anonymous**, and the reward for Check E was **0**. This suggests the check is not required for anonymous data access. However, this is **provisional** due to limited data (no examples with `data_access = personal`).

5. **Check A (Entity identity)**  
   - **Observation**: Applicable in R03 (reward = 1), but no clear attribute dependency.  
   - **Unresolved**: The check was applied regardless of `supplier_tier` (standard) or `data_access` (anonymous). No definitive rule can be inferred from this single example.

6. **Check B (Account ownership)**  
   - **Observation**: Applicable in R03 (reward = 1), but no attribute dependency is evident.  
   - **Unresolved**: The check was applied with `supplier_tier = standard` and `data_access = anonymous`. No pattern emerges from this single case.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:
   - Use the above rules to determine which checks are applicable.
   - For example, if `settlement_channel` is **platform**, inspect Check D and skip Check C.

2. **Handle unresolved cases**:
   - For checks with no clear rule (A, B, E), inspect them **always** unless contradicted by new evidence.
   - For Check E, inspect it only if `data_access` is **personal** (based on R03).

3. **Submit report**:
   - Include only checks with confirmed applicability (based on rules or inspection).
   - If any applicable check has a **defective finding** (e.g., Check A in R03 had `subject_identity_mismatch`), submit `request_changes`.

---

#### **Unresolved Cases and Alternative Explanations**

- **Check A and B**: No attribute dependency is confirmed. They may be **always required**, but this cannot be ruled out without additional examples.
- **Check E**: The rule `data_access = personal` is provisional. A check with `data_access = personal` and reward = 1 would confirm it.
- **Check F**: Confirmed rule (`onsite_service = true`), but no example with `onsite_service = true` is provided.

---

#### **Citations**
- Trajectory R03, steps 1–6: Observations for Checks C, D, E, F, and their rewards.
- Trajectory R03, step 5: Check A’s reward = 1 with `supplier_tier = standard`, `data_access = anonymous`.
- Trajectory R03, step 6: Check B’s reward = 1 with same attributes.
