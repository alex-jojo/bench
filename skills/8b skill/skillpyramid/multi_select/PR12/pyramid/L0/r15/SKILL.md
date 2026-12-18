---
name: multi-select-pr12-r15
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules Inferred from Trajectory R15**  
1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R15, `onsite_service` was `true`, and the check was applied (reward 1). The finding (`onsite_qualification_invalid`) indicates a material defect, but applicability is confirmed by the reward.  
   - **Unresolved**: No evidence rules out `onsite_service` being false requiring this check.  

2. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **anonymous**.  
   - **Evidence**: In R15, `data_access` was `anonymous`, and the check was applied (reward 1). The finding (`consistent`) confirms compliance.  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., premium tier requiring stricter terms), but this is not confirmed.  

3. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: In R15, `supplier_tier` was `premium`, and the check was applied (reward 1). The finding (`consistent`) confirms alignment with the credential.  
   - **Unresolved**: Could also depend on `settlement_region` (e.g., overseas requiring identity checks), but this is not confirmed.  

4. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Evidence**: In R15, `supplier_tier` was `premium`, and the check was applied (reward 1). The finding (`consistent`) confirms entity ID alignment.  
   - **Unresolved**: Could also depend on `settlement_region` or `settlement_channel`, but this is not confirmed.  

5. **Checks C and D (Direct settlement documents, Platform payment authorization)**  
   - **Untested**: No observations in R15 confirm or deny applicability.  
   - **Possible rules**:  
     - **Check C**: May depend on `settlement_channel` being **direct**.  
     - **Check D**: May depend on `settlement_channel` being **platform**.  
   - **Unresolved**: No evidence rules out these checks being required under other conditions.  

#### **Observations and Decisions**  
- **Defective Material**: Check F’s finding (`onsite_qualification_invalid`) triggered `request_changes`, but applicability was confirmed by the reward (1).  
- **Applicable Checks**: A, B, E, and F were applied. C and D remain untested.  
- **Policy Constraints**: Each check depends on **at most two attributes**, but this trajectory only provides partial evidence.  

#### **Procedure for New Applications**  
1. **Inspect Applicable Checks**:  
   - For `onsite_service` = true → inspect **F**.  
   - For `data_access` = anonymous → inspect **E**.  
   - For `supplier_tier` = premium → inspect **A** and **B**.  
   - For `settlement_channel` = direct → inspect **C**.  
   - For `settlement_channel` = platform → inspect **D**.  
2. **Submit Report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., F’s invalid qualification).  
   - Complete all applicable checks regardless of defects.  

#### **Unresolved Cases**  
- **Check C and D**: No data to determine dependencies.  
- **Check E**: Could also depend on `supplier_tier` (premium).  
- **Check A/B**: Could also depend on `settlement_region` (overseas).  

#### **Cited Evidence**  
- **Trajectory R15**: Steps 1–5, rewards for checks A, B, E, and F.  
- **Observations**: Check F’s invalid finding (V1), check E’s consistent terms (V2), and check A/B’s consistent entity IDs (V3, V4).  

This skill is provisional and must be validated against additional trajectories to confirm rules for untested checks (C, D) and alternative conditions for existing checks.
