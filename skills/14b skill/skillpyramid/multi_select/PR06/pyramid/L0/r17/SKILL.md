---
name: multi-select-pr06-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R17**

1. **Check A (Entity identity)**  
   - **Observations**: Applied in this case (reward 1), with applicant name matching credential name.  
   - **Rule**: **Unresolved**. No clear dependency on public attributes (name is not an attribute). May apply universally or require further data.  
   - **Evidence**: Trajectory R17, step 5 (reward 1).

2. **Check B (Account ownership)**  
   - **Observations**: Applied (reward 1). Applicant and account owner entity IDs matched.  
   - **Rule**: **Unresolved**. No explicit attribute link (entity IDs are not public attributes). May depend on supplier_tier (premium here), but insufficient data.  
   - **Evidence**: Trajectory R17, step 2 (reward 1).

3. **Check C (Direct settlement documents)**  
   - **Observations**: Applied (reward 1). Settlement_channel was **direct**.  
   - **Rule**: **Applies when `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R17, step 3 (reward 1).

4. **Check D (Platform payment authorization)**  
   - **Observations**: Did not apply (reward 0). Settlement_channel was **direct**, not `platform`.  
   - **Rule**: **Applies when `settlement_channel` is `platform`**.  
   - **Evidence**: Trajectory R17, step 1 (reward 0).

5. **Check E (Data processing terms)**  
   - **Observations**: Applied (reward 1). `data_access` was **personal**.  
   - **Rule**: **Applies when `data_access` is `personal`**.  
   - **Evidence**: Trajectory R17, step 4 (reward 1).

6. **Check F (Onsite staff credentials)**  
   - **Observations**: Did not apply (reward 0). `onsite_service` was **false**.  
   - **Rule**: **Applies when `onsite_service` is `true`**.  
   - **Evidence**: Trajectory R17, step 6 (reward 0).

---

#### **Procedure for Applying Rules**

1. **Identify public attributes** of the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on rules:  
   - **Check C**: If `settlement_channel` is `direct`.  
   - **Check D**: If `settlement_channel` is `platform`.  
   - **Check E**: If `data_access` is `personal`.  
   - **Check F**: If `onsite_service` is `true`.  
   - **Check A and B**: **Unresolved**; require additional data or explicit policy clarification.

3. **Inspect and report** only applicable checks.  
   - Use findings and evidence IDs from successful inspections.  
   - Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.

---

#### **Unresolved Cases**

- **Check A and B**: No clear dependency on public attributes. Need more trajectories to confirm rules.  
- **Check B**: Potential link to `supplier_tier` (premium in this case), but unverified.  

#### **Final Note**  
This skill is provisional. Re-evaluate with additional trajectories to resolve ambiguities in Check A and B.
