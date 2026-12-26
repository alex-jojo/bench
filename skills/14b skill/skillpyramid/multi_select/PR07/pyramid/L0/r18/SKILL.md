---
name: multi-select-pr07-r18
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules for Each Check**
Each check is required based on the following conditions derived from the observed trajectory **R18**:

1. **Check A (Entity identity)**  
   - **Always required** (no attributes influence applicability).  
   - *Observation*: Applied in R18 (reward=1) despite no explicit attribute dependency.  

2. **Check B (Account ownership)**  
   - **Always required** (no attributes influence applicability).  
   - *Observation*: Applied in R18 (reward=1) regardless of `data_access` (anonymous).  

3. **Check C (Direct settlement documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - *Observation*: In R18, `settlement_channel` was `platform` → **not required** (reward=0).  

4. **Check D (Platform payment authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - *Observation*: Applied in R18 (reward=1) for `platform` channel.  

5. **Check E (Data processing terms)**  
   - **Required if `data_access` is `anonymous` or `personal`**.  
   - *Observation*: Applied in R18 (reward=1) for `data_access=anonymous`.  

6. **Check F (Onsite staff credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - *Observation*: Applied in R18 (reward=1) for `onsite_service=true`.  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks** based on the above rules.  
2. **Collect findings and evidence IDs** from successful inspections.  
3. **Submit a report** with only applicable checks and the decision:  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Unresolved Cases**
- **Check A/B**: No evidence of inapplicability (always required).  
- **Check C/D**: Depends on `settlement_channel`.  
- **Check E**: Depends on `data_access`.  
- **Check F**: Depends on `onsite_service`.  

---

#### **Example Application**
For an application with:  
- `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`:  
  - **Required checks**: A, B, C, E, F.  
  - **Not required**: D.  

---

#### **Citations**
- Trajectory **R18** (step 4: check C reward=0 for `platform` channel; steps 1–6: other checks rewarded 1).  
- Policy constraints: Each check depends on **at most two attributes** (none for A/B; one for others).  

This skill aligns with the observed behavior and avoids overgeneralization.
