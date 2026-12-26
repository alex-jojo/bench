---
name: multi-select-pr12-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R07**
1. **Check E (Data processing terms):**  
   - **Observation:** Applied successfully when `data_access` was `"personal"` (Trajectory R07, Step 1).  
   - **Rule Hypothesis:**  
     - **Applies when:** `data_access` is `"personal"` or `"anonymous"` (since the check verifies purpose limitations, access controls, and deletion terms, which are data-access-related).  
     - **Untested Possibility:** May also apply if `data_access` is `"none"` (requires further evidence).  
     - **Evidence Rules Out:** `data_access` being irrelevant (since it was tested here).  

2. **Check A (Entity identity):**  
   - **Observation:** Applied successfully (Trajectory R07, Step 2).  
   - **Rule Hypothesis:**  
     - **Applies when:** Always required (no attributes tested here; the check compares applicant name to credential name, which is not a public attribute).  
     - **Untested Possibility:** May depend on `supplier_tier` (e.g., premium tiers require stricter identity checks).  
     - **Evidence Rules Out:** No dependency on `settlement_region` or `onsite_service` (no data to confirm).  

3. **Check B (Account ownership):**  
   - **Observation:** Applied successfully (Trajectory R07, Step 3).  
   - **Rule Hypothesis:**  
     - **Applies when:** Always required (entity ID comparison is a standard check, unrelated to public attributes).  
     - **Untested Possibility:** May depend on `supplier_tier` (e.g., premium tiers require stricter ownership verification).  
     - **Evidence Rules Out:** No dependency on `data_access` or `settlement_channel` (no data to confirm).  

4. **Checks C, D, F:**  
   - **Observation:** Not inspected in this trajectory.  
   - **Rule Hypothesis:**  
     - **Untested Possibility:**  
       - **C (Direct settlement documents):** May depend on `settlement_channel` being `"direct"` and `settlement_region` being `"domestic"` (common scenario for direct payments).  
       - **D (Platform payment authorization):** May depend on `settlement_channel` being `"platform"` and `data_access` being `"personal"` (requires authorization for platform-based transactions).  
       - **F (Onsite staff credentials):** May depend on `onsite_service` being `true` and `supplier_tier` being `"premium"` (higher-tier suppliers with onsite services require stricter verification).  
     - **Evidence Rules Out:** No direct link to `data_access` for C or D (requires further testing).  

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - For `data_access` = `"personal"` or `"anonymous"`, inspect **Check E**.  
   - For `supplier_tier` = `"premium"`, inspect **Checks A, B, F** (tentative).  
   - For `settlement_channel` = `"direct"`, inspect **Check C** (tentative).  
   - For `onsite_service` = `true`, inspect **Check F** (tentative).  

2. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., E in this case).  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

#### **Unresolved Cases**
- **Checks A and B:** No attribute dependency confirmed (always required? Or tied to `supplier_tier`?).  
- **Checks C, D, F:** No evidence to confirm attribute dependencies (requires additional trajectories).  

#### **Citations**
- **Trajectory R07:**  
  - Check E applied with `data_access: personal` (Step 1, Reward 1).  
  - Check A applied (Step 2, Reward 1).  
  - Check B applied (Step 3, Reward 1).  

This skill is provisional and requires further data to confirm attribute dependencies for all checks.
