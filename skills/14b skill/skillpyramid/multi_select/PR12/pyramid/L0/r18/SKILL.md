---
name: multi-select-pr12-r18
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Check Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity Identity)**  
   - **Observations**: Applied in this case (reward = 1). The applicant's name matched the credential's name.  
   - **Rule**: Likely **always required**, as no public attributes were explicitly tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on public attributes (e.g., `supplier_tier` or `settlement_region`).  

2. **Check B (Account Ownership)**  
   - **Observations**: Applied (reward = 1). Applicant's entity ID matched the account owner's.  
   - **Rule**: Likely **always required**, as no public attributes were tied to its applicability.  
   - **Unresolved**: No evidence to confirm dependency on public attributes (e.g., `data_access`).  

3. **Check C (Direct Settlement Documents)**  
   - **Observations**: **Not applied** (reward = 0). Settlement channel was `direct`, but the check was not required.  
   - **Rule**: **Not applicable** under this configuration.  
   - **Unresolved**: Cannot confirm if `settlement_channel = direct` is a condition for applicability (conflict with reward = 0).  

4. **Check D (Platform Payment Authorization)**  
   - **Observations**: **Not applied** (reward = 0). Settlement channel was `direct`.  
   - **Rule**: **Applicable only if `settlement_channel = platform`**.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).  

5. **Check E (Data Processing Terms)**  
   - **Observations**: Applied (reward = 1). Data access was `personal`, and all terms were present.  
   - **Rule**: **Applicable if `data_access = personal`**.  
   - **Unresolved**: No data for `data_access = anonymous` or `none`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Observations**: **Not applied** (reward = 0). Onsite service was `true`, but the check was not required.  
   - **Rule**: **Unresolved**. No clear dependency on `onsite_service` or other attributes.  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks** where the rule is confirmed (e.g., Check D if `settlement_channel = platform`, Check E if `data_access = personal`).  
2. **Include Check A and B** in all reports (tentatively always required).  
3. **Exclude Check C and F** unless further data confirms their applicability.  
4. **Submit a report** with findings for applicable checks and a decision of `approve` if all findings are `consistent`.  

#### **Unresolved Cases**
- **Check C**: `settlement_channel = direct` does not confirm applicability (conflict with reward = 0).  
- **Check F**: `onsite_service = true` does not confirm applicability (conflict with reward = 0).  
- **Check A/B**: No public attributes confirmed as conditions; require more data to validate.  

#### **Citations**
- Trajectory R18:  
  - Check D: `settlement_channel = direct` → reward = 0 (not applied).  
  - Check E: `data_access = personal` → reward = 1 (applied).  
  - Check C: `settlement_channel = direct` → reward = 0 (not applied).  

This skill preserves alternative explanations and avoids overgeneralization from limited evidence.
