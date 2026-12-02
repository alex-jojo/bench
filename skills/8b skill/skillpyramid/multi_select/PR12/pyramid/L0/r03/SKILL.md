---
name: multi-select-pr12-r03
description: |
  Provisional Skill: Supplier Application Review Rules
---

```markdown
# Provisional Skill: Supplier Application Review Rules

## Applicability Rules (Based on R03 Trajectory)
1. **Check C (Direct settlement documents)**  
   - **Applicable if** `settlement_channel == "direct"`  
   - **Inapplicable if** `settlement_channel == "platform"` (observed in R03: reward 0 for platform channel)  
   - *Unresolved*: No evidence for cases where `settlement_channel` is neither direct nor platform.

2. **Check D (Platform payment authorization)**  
   - **Applicable if** `settlement_channel == "platform"`  
   - *Unresolved*: No evidence for cases where `settlement_channel` is neither direct nor platform.

3. **Check E (Data processing terms)**  
   - **Applicable if** `data_access != "none"` (observed in R03: reward 1 for "anonymous")  
   - **Inapplicable if** `data_access == "none"`  
   - *Unresolved*: No evidence for cases where `data_access` is "personal".

4. **Check F (Onsite staff credentials)**  
   - **Applicable if** `onsite_service == true`  
   - **Inapplicable if** `onsite_service == false` (observed in R03: reward 0 for false)  
   - *Unresolved*: No evidence for cases where `onsite_service` is undefined.

5. **Checks A and B (Entity identity, Account ownership)**  
   - **Always applicable** (observed in R03: reward 1 for both checks regardless of attributes)  
   - *Unresolved*: No attribute dependency identified, but policy states checks are independent.

## Procedure for New Applications
1. **Inspect mandatory checks**: Always perform A and B.  
2. **Conditional checks**:  
   - Inspect C if `settlement_channel == "direct"`.  
   - Inspect D if `settlement_channel == "platform"`.  
   - Inspect E if `data_access != "none"`.  
   - Inspect F if `onsite_service == true`.  
3. **Submit report**:  
   - Use findings from successful inspections.  
   - Decide "approve" if all applicable checks are consistent; otherwise, "request_changes".  

## Resolved vs. Unresolved Cases
- **Resolved**: Rules for C, D, E, F (based on R03).  
- **Unresolved**:  
  - Check A/B dependency (no attribute link observed).  
  - Edge cases for `settlement_channel`, `data_access`, and `onsite_service` (e.g., undefined values).  

## Cited Evidence
- **R03, Step 4**: Check C reward 0 for `settlement_channel == "platform"`.  
- **R03, Step 5**: Check E reward 1 for `data_access == "anonymous"`.  
- **R03, Step 1/2**: Checks A/B always rewarded 1.  
- **R03, Step 1**: Check F not inspected (onsite_service == false).  
``` 

This skill is provisional and applies only to the observed conditions in R03. Additional trajectories are needed to confirm rules for edge cases.
