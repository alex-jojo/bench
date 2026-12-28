---
name: multi-select-pr07-r20
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Based on Trajectory R20 (Step 1–5)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: Inspected and passed (reward 1) for the application with `supplier_name` "S1" and `credential_name` "S1".  
   - **Unresolved**: No attribute directly ties to this check, but the check was applied in all tested cases.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: Inspected and passed (reward 1) for the application with matching `applicant_entity_id` and `account_owner_entity_id`.  
   - **Unresolved**: No attribute directly ties to this check, but the check was applied in all tested cases.  

3. **Check D (Platform Payment Authorization)**  
   - **Rule**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: Inspected and passed (reward 1) for the application with `settlement_channel` "platform".  
   - **Unresolved**: No other cases tested for `settlement_channel` = "domestic".  

4. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **not none** (i.e., "anonymous" or "personal").  
   - **Evidence**: Inspected and passed (reward 1) for the application with `data_access` "anonymous".  
   - **Unresolved**: No cases tested for `data_access` = "none".  

5. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Untested.  
   - **Evidence**: Not inspected in this trajectory. The application has `onsite_service` = **false**, but this does not confirm the check’s applicability.  
   - **Unresolved**: Requires further testing with `onsite_service` = **true** to determine if it applies.  

---

#### **Key Distinguishings**  
- **Tested Possibility**: Check D applies when `settlement_channel` is "platform".  
- **Untested Possibility**: Check F’s applicability depends on `onsite_service` = **true**, but no evidence is available in this trajectory.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Always include in the report.  
2. **Check B**: Always include in the report.  
3. **Check D**: Include if `settlement_channel` = "platform".  
4. **Check E**: Include if `data_access` ≠ "none".  
5. **Check F**: Only include if `onsite_service` = "true" (requires further testing).  

**Submit Report**: Include all applicable checks (A, B, D, E) with findings and evidence IDs. Use `request_changes` if any finding is defective; otherwise, `approve`.  

**Unresolved**: Check F’s applicability remains unverified. Further trajectories with `onsite_service` = "true" are needed to confirm its rules.  

---  
**Cited Trajectory**: R20 (Steps 1–5).  
**Final Decision**: Based on observed evidence, submit a report with checks A, B, D, and E as applicable.
