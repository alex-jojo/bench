---
name: multi-select-pr02-r14
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check C (Direct settlement documents)**  
   - **Applies when** `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R14, Step 1 (reward 1). The application's `settlement_channel` is "direct," and the check was inspected and applied.  
   - **Untested possibility**: Could depend on other attributes (e.g., `settlement_region`), but this case confirms direct channel triggers applicability.

2. **Check E (Data processing terms)**  
   - **Applies when** `data_access == "personal"`  
   - **Evidence**: Trajectory R14, Step 3 (reward 1). The application's `data_access` is "personal," and the check was inspected and applied.  
   - **Untested possibility**: Could depend on `supplier_tier`, but this case confirms personal data access triggers applicability.

3. **Check F (Onsite staff credentials)**  
   - **Applies when** `onsite_service == false`  
   - **Evidence**: Trajectory R14, Step 2 (reward 0). The application's `onsite_service` is `true`, and the check was inspected but not applicable.  
   - **Ruled out**: Directly contradicted by `onsite_service == true`.

4. **Check D (Platform payment authorization)**  
   - **Applies when** `settlement_channel == "platform"`  
   - **Evidence**: Trajectory R14, Step 4 (reward 0). The application's `settlement_channel` is "direct," so the check was inspected but not applicable.  
   - **Untested possibility**: Could depend on `settlement_region`, but this case confirms direct channel rules out applicability.

5. **Check A (Entity identity)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Trajectory R14, Step 5 (reward 1). The check was inspected and applied, but no attribute variation was tested.  
   - **Unresolved**: Requires further testing to confirm if it is universally required or depends on attributes like `supplier_tier`.

6. **Check B (Account ownership)**  
   - **Applies always** (no attribute dependency observed).  
   - **Evidence**: Trajectory R14, Step 6 (reward 1). The check was inspected and applied, but no attribute variation was tested.  
   - **Unresolved**: Requires further testing to confirm if it is universally required or depends on attributes like `supplier_tier`.

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `settlement_channel` to determine applicability of Checks C and D.  
   - Use `data_access` to determine applicability of Check E.  
   - Use `onsite_service` to determine applicability of Check F.  
   - Check A and B are inspected unconditionally (no attribute rule observed).  

2. **Submit report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

#### **Unresolved Cases**
- **Checks A and B**: No evidence of attribute dependencies. May require additional testing to confirm if they are always required.  
- **Check F**: Could depend on other attributes (e.g., `supplier_tier`), but current data only confirms `onsite_service == true` rules it out.  

#### **Citations**
- **Check C**: R14, Step 1 (reward 1).  
- **Check E**: R14, Step 3 (reward 1).  
- **Check F**: R14, Step 2 (reward 0).  
- **Check D**: R14, Step 4 (reward 0).  

This skill is provisional and must be validated with additional trajectories to confirm edge cases.
