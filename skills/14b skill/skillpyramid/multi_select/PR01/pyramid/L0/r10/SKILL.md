---
name: multi-select-pr01-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (based on trajectory R10):**

1. **Check A (Entity identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R10, `supplier_tier` was **premium**, and the reward was **1** for Check A.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

2. **Check B (Account ownership):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R10, `supplier_tier` was **premium**, and the reward was **1** for Check B.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

3. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Observation:** In R10, `settlement_channel` was **direct** and `settlement_region` was **domestic**, and the reward was **0** for Check C.  
   - **Unresolved:** No evidence for conditions where `settlement_region` is overseas.

4. **Check D (Platform payment authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In R10, `settlement_channel` was **direct**, and the reward was **0** for Check D.  
   - **Unresolved:** No evidence for `settlement_channel` being **platform**.

5. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R10, `data_access` was **anonymous**, and the reward was **0** for Check E.  
   - **Unresolved:** No evidence for `data_access` being **personal**.

6. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R10, `onsite_service` was **true**, and the reward was **1** for Check F.  
   - **Unresolved:** No other examples to confirm if this rule holds universally.

---

### Procedure for Applying the Rules

1. **Inspect checks based on attribute conditions:**  
   - For each check, determine if its conditions are met using the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - Example: If `onsite_service` is **true**, inspect Check F.

2. **Submit only applicable checks:**  
   - Include checks with a **reward of 1** (applies) or **defective findings** (even if reward is 1).  
   - Exclude checks with **reward of 0** (does not apply) unless the material is defective (reward 1 for defective material).  

3. **Decision logic:**  
   - Use **`request_changes`** if any applicable check has a **defective finding** (e.g., Check F in R10 had `onsite_qualification_invalid`).  
   - Use **`approve`** if all applicable checks are **consistent**.

---

### Key Observations from R10

- **Check F** was required due to `onsite_service: true`.  
- **Check B** and **Check A** were required due to `supplier_tier: premium`.  
- **Check C** and **Check D** were not required due to `settlement_channel: direct` and `settlement_region: domestic`.  
- **Check E** was not required due to `data_access: anonymous`.

---

### Unresolved Cases

- **Check C** and **Check D** require additional examples to confirm their conditions (e.g., `settlement_region: overseas`, `settlement_channel: platform`).  
- **Check A** and **Check B** depend on `supplier_tier: premium`, but no other examples confirm this rule.  
- **Check E** depends on `data_access: personal`, but no evidence exists for this condition.  

**Note:** These rules are provisional and based on a single trajectory. Further data is needed to confirm universal applicability.
