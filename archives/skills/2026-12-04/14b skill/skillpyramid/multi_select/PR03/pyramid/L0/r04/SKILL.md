---
name: multi-select-pr03-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R04**, the following rules are inferred for each check. Unresolved conditions are noted where evidence is insufficient.

---

**A. Entity identity**  
- **Observation**: Applied (reward=1) when `supplier_name` matched the credential name.  
- **Attribute Link**: Unclear. No public attribute directly ties to this check.  
- **Unresolved**: Requires further data to determine dependency on attributes like `supplier_tier` or others.

**B. Account ownership**  
- **Observation**: Applied (reward=1) when `applicant_entity_id` matched the account owner's ID.  
- **Attribute Link**: Unclear. No public attribute directly ties to this check.  
- **Unresolved**: Requires further data to determine dependency on attributes like `supplier_tier` or others.

**C. Direct settlement documents**  
- **Observation**: Applied (reward=1) when `settlement_channel` was **direct**.  
- **Rule**: ✅ Required if `settlement_channel == "direct"`.  
- **Evidence**: Trajectory R04, step 6 (reward=1).

**D. Platform payment authorization**  
- **Observation**: Not applied (reward=0) when `settlement_channel` was **direct**.  
- **Rule**: ✅ Required if `settlement_channel == "platform"`.  
- **Evidence**: Trajectory R04, step 4 (reward=0).

**E. Data processing terms**  
- **Observation**: Applied (reward=1) when `data_access` was **personal**.  
- **Rule**: ✅ Required if `data_access == "personal"`.  
- **Evidence**: Trajectory R04, step 5 (reward=1).

**F. Onsite staff credentials**  
- **Observation**: Not applied (reward=0) when `onsite_service` was **false**.  
- **Rule**: ✅ Required if `onsite_service == true`.  
- **Evidence**: Trajectory R04, step 1 (reward=0).

---

#### **Procedure for Applying Rules**
1. **Check C**: If `settlement_channel` is **direct**, inspect `C` using `inspect(application_id, "C")`.  
2. **Check D**: If `settlement_channel` is **platform**, inspect `D`.  
3. **Check E**: If `data_access` is **personal**, inspect `E`.  
4. **Check F**: If `onsite_service` is **true**, inspect `F`.  
5. **Checks A & B**: No clear attribute dependency in this trajectory. Inspect only if additional evidence links them to attributes like `supplier_tier` (e.g., premium-tier applications).  

---

#### **Report Submission**
- Include findings for checks **C, E, F** (as per resolved rules).  
- Include checks **A & B** only if further evidence confirms their dependency on attributes.  
- If all applicable checks are **consistent**, submit `approve`. Otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A & B**: No attribute dependency confirmed. Requires additional trajectories to determine applicability.  
- **Edge Cases**: No data on `settlement_channel == "platform"` or `onsite_service == true`.  

**Cite**: Trajectory R04 (steps 1–6).
