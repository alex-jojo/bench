---
name: multi-select-pr06-r03
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules
Based on the trajectory **R03** and observations, the following rules are inferred for each check. These are provisional and derived from the single example provided:

1. **Check A (Entity identity)**  
   - **Applicable always** (no attributes required).  
   - Observed: Reward `1` in trajectory **R03** (step 5), indicating applicability regardless of attributes.  
   - **Unresolved**: No evidence of inapplicability; further data needed to confirm this rule.

2. **Check B (Account ownership)**  
   - **Applicable when** `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - Observed: Reward `1` in trajectory **R03** (step 6) for `data_access = "anonymous"`.  
   - **Untested**: Whether this rule holds for `data_access = "personal"`.

3. **Check C (Direct settlement documents)**  
   - **Applicable when** `settlement_channel = "direct"`.  
   - Observed: Reward `0` in trajectory **R03** (step 2) for `settlement_channel = "platform"`.  
   - **Unresolved**: No evidence for `settlement_channel = "direct"`.

4. **Check D (Platform payment authorization)**  
   - **Applicable when** `settlement_channel = "platform"`.  
   - Observed: Reward `1` in trajectory **R03** (step 3) for `settlement_channel = "platform"`.  
   - **Unresolved**: No evidence for other settlement channels.

5. **Check E (Data processing terms)**  
   - **Applicable when** `data_access = "personal"`.  
   - Observed: Reward `0` in trajectory **R03** (step 1) for `data_access = "anonymous"`.  
   - **Untested**: Whether this rule holds for `data_access = "personal"`.

6. **Check F (Onsite staff credentials)**  
   - **Applicable when** `onsite_service = true`.  
   - Observed: Reward `0` in trajectory **R03** (step 4) for `onsite_service = false`.  
   - **Unresolved**: No evidence for `onsite_service = true`.

---

#### Procedure for Applying Rules
1. **Inspect checks** based on the inferred rules:  
   - Always inspect **A**.  
   - Inspect **B** if `data_access` is `"anonymous"` or `"personal"`.  
   - Inspect **C** if `settlement_channel = "direct"`.  
   - Inspect **D** if `settlement_channel = "platform"`.  
   - Inspect **E** if `data_access = "personal"`.  
   - Inspect **F** if `onsite_service = true`.  

2. **Submit report** with findings and evidence IDs for **all applicable checks**.  
   - **Decision**: Use `request_changes` if any finding is defective (e.g., `subject_identity_mismatch` for **A**).  

---

#### Notes
- **Unresolved cases**: Rules for `data_access = "personal"` (checks **E** and **B**) and `onsite_service = true` (**F**) require further data.  
- **No evidence** for checks **C** and **F** in this trajectory; their rules are inferred from the absence of reward `1` in this case.  
- **Single example** limits generalization; additional trajectories are needed to confirm these rules.  

Citations:  
- Trajectory **R03**, steps 1–7 (evidence IDs: `V1`–`V6`).  
- Reward values and findings from inspection results.
