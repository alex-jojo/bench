---
name: multi-select-pr03-r03
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: In trajectory R03, check A was inspected first and rewarded 1, indicating it is applicable regardless of attributes.  
   - **Unresolved**: No counterexamples observed; rule may depend on unseen attributes.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: In R03, check B was inspected and rewarded 1, confirming applicability.  
   - **Unresolved**: No attribute dependencies observed; rule may be universal.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: **Not required** if `settlement_region` is `domestic`.  
   - **Evidence**: In R03, check C was inspected but rewarded 0, ruling out applicability for domestic settlements.  
   - **Untested**: May depend on `settlement_channel` (e.g., direct vs. platform) or other attributes.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: **Not required** if `settlement_channel` is `direct`.  
   - **Evidence**: In R03, check D was not inspected, but check C’s reward 0 suggests platform checks are conditional.  
   - **Unresolved**: Requires testing for `settlement_channel` = `platform`.  

5. **Check E (Data Processing Terms)**  
   - **Applicability**: **Not required** if `data_access` is `none`.  
   - **Evidence**: In R03, check E was not inspected, but `data_access` = `none` implies inapplicability.  
   - **Untested**: May depend on `data_access` = `personal` or other factors.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: **Not required** if `onsite_service` is `false`.  
   - **Evidence**: In R03, check F was not inspected, but `onsite_service` = `false` implies inapplicability.  
   - **Unresolved**: Requires testing for `onsite_service` = `true`.  

---

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the rules above to determine which checks apply based on the application’s attributes.  
   - For example:  
     - If `settlement_region` = `domestic`, skip Check C.  
     - If `onsite_service` = `true`, include Check F.  

2. **Inspect Required Checks**:  
   - Perform `inspect` calls for applicable checks in any order.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., inconsistent data).  
   - Final decision: `approve` if no defects, otherwise `request_changes`.  

---

#### **Unresolved Cases**  
- **Check C**: May depend on `settlement_channel` (e.g., direct vs. platform) or other attributes.  
- **Check D, E, F**: Rules are inferred from absence of evidence but require further testing.  
- **Check A and B**: No attribute dependencies observed; rules may be universal.  

#### **Citations**  
- **R03, Step 3**: Check C rewarded 0, ruling out applicability for `settlement_region` = `domestic`.  
- **R03, Steps 1–2**: Checks A and B rewarded 1, confirming universal applicability.  

This skill is provisional and must be validated against additional trajectories to refine rules.
