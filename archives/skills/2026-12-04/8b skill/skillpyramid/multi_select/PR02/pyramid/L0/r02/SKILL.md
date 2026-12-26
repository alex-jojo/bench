---
name: multi-select-pr02-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service` is `true`.  
   - **Evidence**: In trajectory R02, check F was inspected but received a reward of `0`, indicating inapplicability. The application had `onsite_service: false`, aligning with the rule that this check is **only required when onsite_service is true**.  
   - **Untested Possibility**: Could other attributes (e.g., `supplier_tier`) influence this check? No evidence is provided to confirm or refute this.  

2. **Check A (Entity Identity)**  
   - **Applicable in this case** (`reward: 1`), but **conditions are unresolved**. The application had `settlement_region: domestic`, `settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`, and `supplier_tier: standard`. No direct link to the check’s applicability is observed.  
   - **Untested Possibility**: May depend on `data_access` or `supplier_tier`. Requires further validation.  

3. **Check B (Account Ownership)**  
   - **Applicable in this case** (`reward: 1`), but **conditions are unresolved**. The application’s `data_access: anonymous` and `supplier_tier: standard` do not directly correlate with the check’s applicability.  
   - **Untested Possibility**: Could depend on `settlement_channel` or `settlement_region`. Requires further validation.  

#### **Excluded Rules**
- **Check C (Direct Settlement Documents)**: Not inspected in this case. Applicability may depend on `settlement_channel: direct` (e.g., if `settlement_channel` is `direct`, this check is required).  
- **Check D (Platform Payment Authorization)**: Not inspected. Applicability may depend on `settlement_channel: platform`.  
- **Check E (Data Processing Terms)**: Not inspected. Applicability may depend on `data_access: personal` or `data_access: anonymous`.  

#### **Procedure for New Applications**
1. **Inspect Check F** first to determine if `onsite_service` is `true`. If yes, include it in the report.  
2. **Inspect Checks A and B** regardless of other attributes, as they were applicable in this case.  
3. **Inspect Checks C, D, E** based on their potential dependencies (e.g., `settlement_channel` for C/D, `data_access` for E).  
4. **Submit the report** with all applicable checks, using findings and evidence IDs from successful inspections.  
5. **Decision**: Use `approve` if all applicable checks pass; otherwise, `request_changes`.  

#### **Unresolved Cases**
- The conditions for checks A, B, C, D, and E remain **untested** in this trajectory. Further examples are required to confirm their applicability rules.  
- The policy’s dependency on **at most two attributes** is not fully validated for all checks.  

#### **Citations**
- **Trajectory R02**: Step 2 (check F reward `0`), step 3 (check B reward `1`), step 1 (check A reward `1`).  
- **Observations**: Rewards and findings are tied to the application’s attributes, but no explicit rules are defined for all checks.  

This skill is provisional and requires additional data to refine applicability rules for checks A, B, C, D, and E.
