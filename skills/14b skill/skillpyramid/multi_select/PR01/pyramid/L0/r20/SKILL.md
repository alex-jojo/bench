---
name: multi-select-pr01-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Trajectory R20**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R20, `onsite_service` was true, and the check was applicable (reward = 1). The finding revealed an invalid onsite qualification.  
   - **Unresolved**: No other checks for this rule are available in the provided data.

2. **Check B (Account Ownership)**  
   - **Possible condition**: `settlement_channel` is **platform**.  
   - **Observation**: In R20, `settlement_channel` was "platform," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on other attributes (e.g., `supplier_tier`).

3. **Check A (Entity Identity)**  
   - **Possible condition**: `data_access` is **anonymous**.  
   - **Observation**: In R20, `data_access` was "anonymous," and the check was applicable (reward = 1).  
   - **Unresolved**: No other examples confirm this rule. Could also depend on `supplier_tier` ("premium" in R20).

#### **Untested Possibilities and Exclusions**
- **Checks C, D, E**: No evidence in R20. Their applicability remains unknown.
- **Check B and A**: The observed conditions (platform settlement, anonymous data access) are **not proven rules** but provisional hypotheses. A single example cannot confirm always/never rules.
- **Check F**: Confirmed rule for `onsite_service = true`. No counterexamples in the data.

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service` is true.  
2. **Inspect Check B** if `settlement_channel` is platform (provisional).  
3. **Inspect Check A** if `data_access` is anonymous (provisional).  
4. **Ignore other checks** (C, D, E) unless new data contradicts this.

#### **Reporting**
- Include only checks with confirmed or provisional applicability (e.g., F, B, A in R20).  
- Use findings and evidence IDs from inspections.  
- If any applicable check has a defective finding (e.g., F in R20), submit `request_changes`.  

**Citations**:  
- Trajectory R20: Steps 1–3 (checks B, A, F).  
- No other trajectories provided for rule validation.
