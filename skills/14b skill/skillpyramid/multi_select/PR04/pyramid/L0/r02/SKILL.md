---
name: multi-select-pr04-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Evidence**: In trajectory `R02`, `settlement_channel="direct"` and `settlement_region="overseas"` → `reward=1` for Check C.  
   - **Unresolved**: No evidence for cases where `settlement_channel` is **platform** or `settlement_region` is **domestic**.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Evidence**: In trajectory `R02`, `data_access="anonymous"` → `reward=1` for Check E.  
   - **Unresolved**: No evidence for `data_access="none"`.

3. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In trajectory `R02`, `onsite_service=false` → `reward=0` for Check F.  
   - **Unresolved**: No evidence for `onsite_service=true`.

4. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. In trajectory `R02`, `reward=1` but no attributes directly link to Check A.  
   - **Possibility**: May always apply, but this cannot be confirmed from this data alone.

5. **Check B (Account ownership)**  
   - **Unresolved**: No clear attribute dependency. In trajectory `R02`, `reward=1` but no attributes directly link to Check B.  
   - **Possibility**: May always apply, but this cannot be confirmed from this data alone.

6. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in this trajectory. No evidence for applicability conditions.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks apply to the current application.  
   - For example, if `settlement_channel="direct"` and `settlement_region="overseas"`, inspect Check C.  

2. **Collect findings and evidence IDs**:  
   - For each applicable check, record the `finding` and `evidence_id` from the inspection result.  

3. **Decision logic**:  
   - If any applicable check has a **defective** finding (e.g., `data_terms_missing` for Check E), submit `request_changes`.  
   - If all applicable checks are **consistent**, submit `approve`.  

4. **Submission**:  
   - Use `submit_report` with the collected checks, findings, and decision.  

---

#### **Key Observations from Trajectory R02**
- **Check C**: Applied due to `settlement_channel="direct"` and `settlement_region="overseas"` → `reward=1`.  
- **Check E**: Applied due to `data_access="anonymous"` → `reward=1`, but finding was `data_terms_missing`.  
- **Check F**: Did not apply due to `onsite_service=false` → `reward=0`.  
- **Check A and B**: Applied with `reward=1`, but no attributes directly link to their applicability.  

---

#### **Unresolved Cases**
- **Check A and B**: No attributes clearly determine their applicability. Further data is needed.  
- **Check D**: No evidence for conditions under which it applies.  
- **Check F**: No evidence for `onsite_service=true`.  

This skill is provisional and must be refined with additional trajectories.
