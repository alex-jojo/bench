---
name: multi-select-pr03-r13
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Supported Rules**  
1. **Check B (Account Ownership)**  
   - **Applicability**: Required when `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R13, Check B was applied (reward 1) for a `premium` tier application. The finding revealed an `account_owner_mismatch`, indicating the check depends on entity ID alignment, which may correlate with tier-specific verification requirements.  
   - **Unresolved**: No data confirms if this rule applies to other tiers (e.g., `standard`).  

2. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access` is `anonymous` or `personal`.  
   - **Evidence**: In trajectory R13, Check E was inspected but marked inapplicable (reward 0) for `data_access: none`. This suggests the check is conditional on non-`none` data access.  
   - **Unresolved**: No evidence confirms if `settlement_region` or `settlement_channel` influence this check.  

3. **Check A (Entity Identity)**  
   - **Applicability**: Required when `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R13, Check A was applied (reward 1) for a `premium` tier application. The finding (`consistent`) confirms name-credential alignment.  
   - **Unresolved**: No data confirms if this rule applies to other tiers.  

**Unresolved Cases**  
- **Check C (Direct Settlement Documents)**: No observations in R13. Applicability depends on `settlement_channel` (direct vs. platform), but no evidence is available.  
- **Check D (Platform Payment Authorization)**: No observations in R13. Applicability depends on `settlement_channel` (platform) and possibly `settlement_region`, but no evidence is available.  
- **Check F (Onsite Staff Credentials)**: No observations in R13. Applicability depends on `onsite_service` (true/false), but no evidence is available.  

**Procedure for New Applications**  
1. Inspect **Check B** if `supplier_tier` is `premium`.  
2. Inspect **Check E** if `data_access` is `anonymous` or `personal`.  
3. Inspect **Check A** if `supplier_tier` is `premium`.  
4. For other checks (C, D, F), inspect based on unresolved conditions (e.g., `settlement_channel` for C/D, `onsite_service` for F).  
5. Submit a report with findings and evidence IDs for all applicable checks. Use `request_changes` if any findings are defective (e.g., `account_owner_mismatch`).  

**Citations**  
- Trajectory R13, Step 1: Check B applied for `premium` tier (reward 1).  
- Trajectory R13, Step 2: Check E inapplicable for `data_access: none` (reward 0).  
- Trajectory R13, Step 3: Check A applied for `premium` tier (reward 1).  

**Notes**  
- A single example cannot establish universal rules. Further trajectories are needed to confirm dependencies.  
- Material defects (e.g., `account_owner_mismatch`) do not affect applicability but may trigger `request_changes`.  
- The policy remains fixed, but additional data is required to resolve unresolved conditions.
