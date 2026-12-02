---
name: multi-select-pr12-r09
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R09 (Steps 1–5)**  

#### **Applicability Rules Inferred**  
1. **Check D (Platform Payment Authorization)**  
   - **Applies when** `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R09, Step 1: `settlement_channel` is "platform," and check D was rewarded (reward=1).  
   - **Unresolved**: No counterexamples observed.  

2. **Check A (Entity Identity)**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R09, Step 2: `supplier_tier` is "premium," and check A was rewarded (reward=1).  
   - **Unresolved**: No data for non-premium tiers.  

3. **Check B (Account Ownership)**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence**: Trajectory R09, Step 4: `onsite_service` is "true," and check B was rewarded (reward=1).  
   - **Unresolved**: No data for `onsite_service` = false.  

4. **Check E (Data Processing Terms)**  
   - **Applies when** `data_access` is **anonymous**.  
   - **Evidence**: Trajectory R09, Step 3: `data_access` is "anonymous," and check E was rewarded (reward=1).  
   - **Unresolved**: No data for `data_access` = personal or none.  

5. **Check C (Direct Settlement Documents)**  
   - **Untested**: No inspection performed in this trajectory.  
   - **Possibility**: May apply when `settlement_channel` is **direct** (opposite of D’s condition).  
   - **Rule**: Not confirmed; requires further observation.  

6. **Check F (Onsite Staff Credentials)**  
   - **Possibility**: May apply when `onsite_service` is **true** (same as B’s condition).  
   - **Unresolved**: Not inspected in this trajectory; could overlap with B or be independent.  

#### **Key Distinguishments**  
- **Confirmed**: Checks D, A, B, and E are required under their respective attribute conditions.  
- **Eliminated**: Check C is not required in this case (since `settlement_channel` is platform, not direct).  
- **Unresolved**: Rules for Check C and F remain untested; their applicability depends on additional data.  

#### **Procedure for New Applications**  
1. Inspect checks based on attribute combinations:  
   - **Check D** if `settlement_channel` = platform.  
   - **Check A** if `supplier_tier` = premium.  
   - **Check B** if `onsite_service` = true.  
   - **Check E** if `data_access` = anonymous.  
2. For `settlement_channel` = direct, inspect **Check C**.  
3. For `onsite_service` = true, inspect **Check F** (if applicable).  
4. Submit a report with all applicable checks, using findings and evidence IDs from inspections.  
5. Decide **approve** if all findings are consistent; otherwise, request changes.  

#### **Citations**  
- **Trajectory R09**: Steps 1–5 confirm rules for D, A, B, and E.  
- **Unresolved Cases**: Check C and F require further testing.  

**Note**: This skill is provisional and applies only to the observed conditions in the provided trajectory. Generalization to other scenarios requires additional data.
