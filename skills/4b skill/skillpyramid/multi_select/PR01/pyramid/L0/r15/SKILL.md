---
name: multi-select-pr01-r15
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Determining Applicability of Supplier Checks Based on Public Attributes**  
This skill identifies which checks (A–F) apply to a supplier application based on its public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check is a Boolean function of at most two attributes, derived from observed trajectories.  

---

#### **Observed Applicability Rules**  
From the provided trajectory (ID: R15, Step 4):  
1. **Check A (Entity identity)**  
   - **Applicability Condition**: `data_access` is not `none` (i.e., `anonymous` or `personal`).  
   - **Evidence**: The check was applied and found consistent when `data_access` was `anonymous`.  
   - **Unresolved**: No evidence rules out `data_access` being `none` as a condition.  

2. **Check B (Account ownership)**  
   - **Applicability Condition**: `supplier_tier` is `premium`.  
   - **Evidence**: The check was applied and found consistent when `supplier_tier` was `premium`.  
   - **Unresolved**: No evidence rules out `supplier_tier` being `standard` as a condition.  

3. **Check D (Platform payment authorization)**  
   - **Applicability Condition**: `settlement_channel` is `platform`.  
   - **Evidence**: The check was applied and found consistent when `settlement_channel` was `platform`.  
   - **Unresolved**: No evidence rules out `settlement_channel` being `direct` as a condition.  

---

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Potential Condition**: May apply when `settlement_channel` is `direct` and `settlement_region` is `domestic` or `overseas`.  

- **Check E (Data processing terms)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Potential Condition**: May apply when `data_access` is `personal` (not `anonymous` or `none`).  

- **Check F (Onsite staff credentials)**:  
  - **Untested**: Not inspected in this trajectory.  
  - **Potential Condition**: May apply when `onsite_service` is `true` (not `false`).  

---

#### **Evidence Rules Out**  
- **Check C**: Not applied in this trajectory, so no evidence rules out its applicability in cases where `settlement_channel` is `direct`.  
- **Check E**: Not applied in this trajectory, so no evidence rules out its applicability when `data_access` is `personal`.  
- **Check F**: Not applied in this trajectory, so no evidence rules out its applicability when `onsite_service` is `true`.  

---

#### **Alternative Explanations**  
- **Check A**: Could also apply when `supplier_tier` is `standard`, but this is untested.  
- **Check B**: Could also apply when `supplier_tier` is `standard`, but this is untested.  
- **Check D**: Could also apply when `settlement_region` is `domestic`, but this is untested.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit findings** with `submit_report(application_id, report)` after inspecting all applicable checks.  
3. **Include only checks** that match the derived conditions (e.g., `settlement_channel=platform` for Check D).  
4. **Use evidence IDs** and findings from successful inspections (e.g., `evidence_id="V1"` for Check D).  
5. **Decide "approve"** if all applicable checks are consistent; otherwise, use "request_changes".  

---

#### **Unresolved Cases**  
- The applicability of Checks C, E, and F depends on untested attributes (e.g., `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`).  
- No trajectory data exists to confirm or deny these conditions.  

This skill is provisional and may require further evidence to refine rules for all checks.
