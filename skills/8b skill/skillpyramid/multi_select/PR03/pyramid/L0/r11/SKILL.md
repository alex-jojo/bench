---
name: multi-select-pr03-r11
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules for Checks**  
Based on the trajectory **R11** (step rewards and observations):  

1. **Check A (Entity identity)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R11, step 5: `supplier_tier` is "premium", and check A was rewarded (reward=1).  
   - **Unresolved**: No data on non-premium tiers.  

2. **Check B (Account ownership)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Evidence**: Trajectory R11, step 1: `onsite_service` is "true", and check B was rewarded (reward=1).  
   - **Unresolved**: No data on cases where `onsite_service` is false.  

3. **Check C (Direct settlement documents)**  
   - **Applicability**: Required if `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R11, step 4: `settlement_channel` is "direct", and check C was rewarded (reward=1).  
   - **Unresolved**: No data on platform settlements.  

4. **Check E (Data processing terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Evidence**: Trajectory R11, step 2: `data_access` is "personal", and check E was rewarded (reward=1).  
   - **Unresolved**: No data on anonymous data access.  

5. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Evidence**: Trajectory R11, step 3: `onsite_service` is "true", and check F was rewarded (reward=1).  
   - **Defect**: Found "onsite_qualification_invalid" (step 3, reward=1).  

6. **Check D (Platform payment authorization)**  
   - **Untested**: No inspection performed in trajectory R11.  
   - **Possibility**: May depend on `settlement_channel` being **platform** (unconfirmed).  

#### **Procedure for Applying Rules**  
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Check A: If `supplier_tier` is "premium".  
   - Check B: If `onsite_service` is "true".  
   - Check C: If `settlement_channel` is "direct".  
   - Check E: If `data_access` is "personal".  
   - Check F: If `onsite_service` is "true".  
   - Check D: If `settlement_channel` is "platform" (untested).  
3. **Inspect Checks**: Use `inspect` for each applicable check, collecting findings and evidence IDs.  
4. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Decide "request_changes" if any finding is defective (e.g., Check F in R11).  
   - Use "approve" if all findings are valid.  

#### **Unresolved Cases**  
- **Check D**: No evidence from R11 to confirm or deny its conditions.  
- **Generalization**: A single example (R11) cannot establish "always" or "never" rules. For instance, Check B and F both depend on `onsite_service`, but their exact conditions (e.g., tier-specific triggers) remain unclear.  

#### **Citations**  
- **Check A**: Trajectory R11, step 5 (reward=1).  
- **Check B**: Trajectory R11, step 1 (reward=1).  
- **Check C**: Trajectory R11, step 4 (reward=1).  
- **Check E**: Trajectory R11, step 2 (reward=1).  
- **Check F**: Trajectory R11, step 3 (reward=1, defect found).  

This skill is provisional and requires further testing on applications with varying attributes to confirm edge cases.
