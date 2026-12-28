---
name: multi-select-pr04-r13
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Determining Applicability of Checks Based on Supplier Attributes**

**Applicability Rules:**

1. **Check D (Platform Payment Authorization)**  
   - **Condition:** When `settlement_channel` is **platform**.  
   - **Observation:** In the recorded trajectory (Trajectory ID: R13, Step 1), the check was applied and found consistent when `settlement_channel` is **platform**. The reward for this inspection was **1**, confirming its applicability.  
   - **Untested Possibility:** If `settlement_channel` were **direct**, this check might still apply, but the trajectory does not test this scenario.  

2. **Check E (Data Processing Terms)**  
   - **Condition:** When `data_access` is **personal**.  
   - **Observation:** In the same trajectory (Trajectory ID: R13, Step 3), the check was applied and found consistent when `data_access` is **personal**. The reward was **1**, confirming applicability.  
   - **Untested Possibility:** If `data_access` were **anonymous**, this check might still apply, but the trajectory does not test this scenario.  

3. **Check A (Entity Identity)**  
   - **Condition:** When `onsite_service` is **true**.  
   - **Observation:** In the trajectory (Trajectory ID: R13, Step 2), the check was applied and found consistent when `onsite_service` is **true**. The reward was **1**, confirming applicability.  
   - **Untested Possibility:** If `onsite_service` were **false**, this check might still apply, but the trajectory does not test this scenario.  

**Unresolved Cases:**  
- **Check B (Account Ownership):** Not tested in this trajectory. Its applicability may depend on attributes like `supplier_tier` or `settlement_region`, but the trajectory does not provide evidence.  
- **Check C (Direct Settlement Documents):** Not tested in this trajectory. Its applicability may depend on `settlement_region` (e.g., **domestic** vs. **overseas**), but the trajectory does not confirm this.  
- **Check F (Onsite Staff Credentials):** Not tested in this trajectory. Its applicability may depend on `onsite_service` or `supplier_tier`, but the trajectory does not confirm this.  

**Policy Notes:**  
- Each check is a Boolean function of **at most two attributes**, as per the fixed review policy.  
- The trajectory confirms that **Check D** is required when `settlement_channel` is **platform**, **Check E** when `data_access` is **personal**, and **Check A** when `onsite_service` is **true**.  
- Alternative explanations (e.g., `supplier_tier` influencing other checks) remain untested and cannot be ruled out.  

**Procedure for New Applications:**  
1. For each check, evaluate the applicable attributes (e.g., `settlement_channel` for Check D).  
2. Inspect the check if the attribute conditions are met.  
3. Submit a report with findings, evidence IDs, and a decision (**approve** if all checks are consistent; **request_changes** if any defect is found).  

**Citation:**  
- Trajectory R13 (Step 1, 2, 3) confirms the applicability of Checks D, A, and E under their respective conditions.  
- No evidence is provided for other checks (B, C, F), so their applicability remains unresolved.  

**Final Decision:**  
- **Approve** the application if all applicable checks (D, A, E) are consistent.  
- **Request changes** if any check fails or is defective.
