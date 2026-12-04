---
name: multi-select-pr06-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R14)**

1. **Check C (Direct settlement documents)**  
   - **Established Condition**: Applies when `settlement_channel` is **direct**.  
   - **Observation**: In R14, `settlement_channel` was "direct," and the inspection returned a reward of **1** (indicating applicability).  
   - **Untested Possibility**: Could `settlement_region` (e.g., "overseas") or `supplier_tier` ("standard") influence this check? No evidence in this trajectory.  
   - **Evidence**: `observation.reward=1` for check C in step 1 of R14.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Established Condition**: Both checks applied in this case, but **no attribute dependency is confirmed**.  
   - **Observation**: Both checks returned reward=1, but the attributes (`supplier_name`, `applicant_entity_id`, `account_owner_entity_id`) were all matching.  
   - **Untested Possibility**: Are these checks always required, or do they depend on attributes like `supplier_tier` or `data_access`? No evidence in this trajectory.  
   - **Evidence**: Rewards=1 for checks A and B in steps 2 and 3 of R14.

3. **Checks D, E, F**  
   - **No Observations**: None of these checks were inspected in R14.  
   - **Untested Possibility**:  
     - **Check D (Platform payment authorization)**: Might apply if `settlement_channel` were "platform."  
     - **Check E (Data processing terms)**: Might depend on `data_access` (e.g., "personal" vs. "anonymous").  
     - **Check F (Onsite staff credentials)**: Might apply if `onsite_service` were **true** (as it was in R14).  
   - **Evidence**: No reward or inspection data for these checks in R14.

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `settlement_channel` and `data_access`).  
- **No attribute dependencies** are confirmed for checks A, B, D, E, or F in this trajectory.  
- **Single example cannot confirm always/never rules** (e.g., check C applies for "direct" but may have exceptions).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - **Check C**: Always inspect if `settlement_channel` is "direct."  
   - **Check F**: Consider inspecting if `onsite_service` is **true** (untested in R14).  
   - **Other checks**: Inspect all checks (A–F) unless attribute-specific rules are confirmed.  

2. **Report only applicable checks**:  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Preserve alternatives**:  
   - Do not assume checks A/B are always required (e.g., if `supplier_tier` is "premium").  
   - Do not assume check F applies solely based on `onsite_service=true`.

---

#### **Unresolved Cases**
- **Check D**: No evidence for "platform" settlement_channel.  
- **Check E**: No evidence for "personal" data_access.  
- **Check F**: `onsite_service=true` in R14, but check F was not inspected.  

**Cite**: Trajectory R14, steps 1–4.
