---
name: multi-select-pr03-r02
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Applicable **only if** `settlement_channel == "direct"`.  
   - **Evidence**: In the trajectory, `settlement_channel` was "platform" (reward 0 for first inspection), indicating inapplicability.  
   - **Unresolved**: No data for cases where `settlement_channel` is "direct".

2. **Check D (Platform payment authorization)**  
   - **Rule**: Applicable **if** `settlement_channel == "platform"`.  
   - **Evidence**: Trajectory shows reward 1 for first inspection when `settlement_channel` was "platform".  
   - **Unresolved**: No data for cases where `settlement_channel` is "direct".

3. **Check F (Onsite staff credentials)**  
   - **Rule**: Applicable **only if** `onsite_service == true`.  
   - **Evidence**: Trajectory shows reward 0 for first inspection when `onsite_service` was false.  
   - **Unresolved**: No data for cases where `onsite_service` is true.

4. **Check E (Data processing terms)**  
   - **Rule**: Applicable **if** `data_access == "anonymous"` **and** `supplier_tier == "standard"`.  
   - **Evidence**: Trajectory shows reward 1 for first inspection with `data_access` as "anonymous" and `supplier_tier` as "standard".  
   - **Unresolved**: No data for other combinations (e.g., `data_access == "personal"`).

5. **Check A (Entity identity)**  
   - **Rule**: **Always applicable** (no attribute dependency observed).  
   - **Evidence**: Reward 1 for first inspection, with no attribute constraints noted in the trajectory.  
   - **Unresolved**: Could depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).

6. **Check B (Account ownership)**  
   - **Rule**: **Always applicable** (no attribute dependency observed).  
   - **Evidence**: Reward 1 for first inspection, with no attribute constraints noted in the trajectory.  
   - **Unresolved**: Could depend on unobserved attributes (e.g., `data_access` or `settlement_region`).

---

#### **Procedure for Applying Rules**
1. **Determine Applicability**  
   - Inspect checks based on the above rules. For example:  
     - If `settlement_channel == "platform"`, inspect **Check D**.  
     - If `onsite_service == true`, inspect **Check F**.  
     - If `data_access == "anonymous"` and `supplier_tier == "standard"`, inspect **Check E**.  
     - Always inspect **Check A** and **Check B** regardless of attributes.  

2. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in Check B).  
   - Complete all applicable checks even if defects are found.  

3. **Handle Unresolved Cases**  
   - For checks with unresolved conditions (e.g., Check C when `settlement_channel` is "direct"), inspect based on the rule but note the lack of data.  

---

#### **Key Observations**
- **Defective Material**: Check B’s finding (`account_owner_mismatch`) does not affect applicability but triggers a `request_changes` decision.  
- **Untested Possibilities**:  
  - Check C’s applicability when `settlement_channel` is "direct" remains untested.  
  - Check B’s dependency on attributes (e.g., `data_access`) is unresolved.  
- **Evidence Rules Out**:  
  - Check C is **not applicable** when `settlement_channel` is "platform" (reward 0).  
  - Check F is **not applicable** when `onsite_service` is false (reward 0).  

---

#### **Citations**
- **Trajectory R02, Step 6**: Check C reward 0 confirms inapplicability when `settlement_channel` is "platform".  
- **Trajectory R02, Step 5**: Check B reward 1 confirms applicability regardless of attributes.  
- **Trajectory R02, Step 2**: Check F reward 0 confirms inapplicability when `onsite_service` is false.  

This skill is provisional and requires further testing to resolve unresolved conditions.
