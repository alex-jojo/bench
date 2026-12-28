---
name: multi-select-pr10-r16
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Applicability Rules for Supplier Checks**  
Based on the recorded trajectory (R16) and public attributes, the following rules determine when each check applies:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is `standard`.  
   - **Evidence**: In R16, `supplier_tier` is `standard`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is `standard`.  
   - **Evidence**: In R16, `supplier_tier` is `standard`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel` is `direct`.  
   - **Evidence**: In R16, `settlement_channel` is `platform`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `domestic` regions? No evidence is available for this case.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: In R16, `settlement_channel` is `platform`, and the check was found consistent with a reward of 1.  
   - **Untested possibility**: Could the check apply to `domestic` regions? No evidence is available for this case.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is `personal`.  
   - **Evidence**: In R16, `data_access` is `anonymous`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `anonymous` data? No evidence is available for this case.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Evidence**: In R16, `onsite_service` is `false`, and the check was not applicable (reward 0).  
   - **Untested possibility**: Could the check apply to `premium` tiers? No evidence is available for this case.  

---

**Procedure for Applying Rules**  
1. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
2. **Submit findings** with `submit_report(application_id, report)` after inspecting all applicable checks.  
3. **Include only applicable checks** in the report, using findings and evidence IDs from the trajectory.  
4. **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any finding is defective.  

**Unresolved Cases**  
- **Check A/B**: No evidence for `premium` tiers.  
- **Check E**: No evidence for `anonymous` data.  
- **Check F**: No evidence for `premium` tiers.  

**Citation**  
- Trajectory ID: `R16`, Step 2 (Check A), Step 5 (Check B), Step 3 (Check D), Step 4 (Check E), Step 6 (Check F).  
- Public attributes: `supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`.  

This skill is grounded in the trajectory's observed outcomes and the fixed policy, preserving alternative explanations for untested scenarios.
