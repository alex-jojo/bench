---
name: multi-select-pr04-r05
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### Applicability Rules for Each Check
Based on the observed trajectory (R05), the following conditions govern check applicability. **Unresolved cases** are noted where evidence is insufficient to determine a rule.

---

**A. Entity identity**  
- **Observation**: Applied (reward 1) in this case.  
- **Unresolved**: No attributes directly link to this check. May depend on unknown factors or always apply.  
- **Action**: Inspect if no clear rule is identified.

**B. Account ownership**  
- **Observation**: Applied (reward 1) with `supplier_tier: standard`.  
- **Unresolved**: No attributes explicitly tie to this check. May depend on `supplier_tier` or other unobserved factors.  
- **Action**: Inspect if `supplier_tier` is standard or unresolved.

**C. Direct settlement documents**  
- **Observation**: Not applied (reward 0) with `settlement_channel: platform`.  
- **Rule**: **Applies only when `settlement_channel: direct`**.  
- **Action**: Skip if `settlement_channel: platform`.

**D. Platform payment authorization**  
- **Observation**: Applied (reward 1) with `settlement_channel: platform`.  
- **Rule**: **Applies only when `settlement_channel: platform`**.  
- **Action**: Inspect if `settlement_channel: platform`.

**E. Data processing terms**  
- **Observation**: Applied (reward 1) with `data_access: anonymous`.  
- **Rule**: **Applies when `data_access: anonymous` or `data_access: personal`**.  
- **Action**: Inspect if `data_access: anonymous` or `personal`.

**F. Onsite staff credentials**  
- **Observation**: Not applied (reward 0) with `onsite_service: false`.  
- **Rule**: **Applies only when `onsite_service: true`**.  
- **Action**: Skip if `onsite_service: false`.

---

#### Procedure for Applying Rules
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Determine applicable checks** using the `determine-check-applicability-based-on-attributes` skill.  
3. **Inspect checks** as directed by the output of the applicability determination.  
4. **Submit report** with findings and evidence IDs for all applicable checks.  
5. **Decision**:  
   - **Approve** if all findings are "consistent".  
   - **Request changes** if any finding is defective (e.g., `account_owner_mismatch`).

---

#### Notes
- **Unresolved cases**: A and B require further data to confirm rules.  
- **Example evidence**: In R05, Check B was applied with `supplier_tier: standard`, but no attribute explicitly triggers it.  
- **Material validity**: A defective finding (e.g., `account_owner_mismatch`) does not negate applicability (reward 1 still applies).  

This skill is grounded in trajectory R05 and adheres to the policy constraints. Unresolved conditions should be validated with additional data.

[reuse skill: determine-check-applicability-based-on-attributes | when: determining check applicability | provides: list of applicable check IDs]
