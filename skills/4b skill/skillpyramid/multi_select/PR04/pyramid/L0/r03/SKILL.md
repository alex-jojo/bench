---
name: multi-select-pr04-r03
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicability Rules Based on Observations**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In the trajectory (R03, step 1), check E was successfully inspected (reward 1) with `data_access: personal`, confirming its applicability under this condition.  
   - **Unresolved**: No evidence rules out `data_access: anonymous` or `data_access: none`.  

2. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **personal** **and** `supplier_tier` is **standard**.  
   - **Evidence**: In the trajectory (R03, step 2), check A was applied (reward 1) with `data_access: personal` and `supplier_tier: standard`.  
   - **Unresolved**: No evidence rules out other combinations (e.g., `data_access: anonymous` or `supplier_tier: premium`).  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **platform**.  
   - **Evidence**: In the trajectory (R03, step 3), check C was inspected (reward 0) with `settlement_channel: platform`, confirming it is not applicable here.  
   - **Unresolved**: No evidence rules out `settlement_channel: direct` for this check.  

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**  
  - **Untested**: No observations in the trajectory (R03) for this check.  
  - **Possible rule**: May apply when `settlement_channel` is **platform** (based on its name), but this is unverified.  

- **Check F (Onsite staff credentials)**  
  - **Untested**: No observations in the trajectory (R03) for this check.  
  - **Possible rule**: May apply when `onsite_service` is **true** (based on its name), but this is unverified.  

#### **Key Distinguishing Observations**
- **Tested Rule**: Check E applies when `data_access` is **personal** (confirmed by R03, step 1).  
- **Ruled Out**: Check C does not apply when `settlement_channel` is **platform** (confirmed by R03, step 3).  
- **Alternative Explanations**:  
  - Check A’s applicability could depend on `supplier_tier: standard` alone, but the trajectory’s data includes both `data_access: personal` and `supplier_tier: standard`.  
  - No evidence confirms or denies `data_access` or `settlement_channel` for checks D and F.  

#### **Procedure for Applying Rules**
1. **For Check E**: If `data_access` is **personal**, inspect and apply the check.  
2. **For Check A**: If `data_access` is **personal** **and** `supplier_tier` is **standard**, inspect and apply the check.  
3. **For Check C**: If `settlement_channel` is **direct**, inspect and apply the check.  
4. **For Other Checks (D, F)**: No applicable rules are confirmed; further observations are required.  

#### **Final Report Format**
- **Checks to Include**: E, A (if applicable), C (if applicable).  
- **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  
- **Evidence IDs**: Use `evidence_id` from successful inspections (e.g., `V1` for E, `V2` for A).  

**Unresolved Cases**:  
- Check D and F require further observations to determine applicability.  
- The applicability of Check A may depend on additional attributes not tested in this trajectory.  

This skill is grounded in the observed trajectory (R03) and adheres to the policy of using at most two attributes per check.
