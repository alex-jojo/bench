---
name: multi-select-pr12-r12
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Determined by Observations**
1. **Check C (Direct settlement documents)**  
   - **Rule**: Not applicable when `settlement_channel` is **platform**.  
   - **Evidence**: In the trajectory (R12, step 1), Check C was inspected but found **inapplicable** (reward 0). The application has `settlement_channel: platform`, which rules out this check.  
   - **Untested Possibility**: Could Check C apply if `settlement_channel` is **direct**? No evidence is provided for this scenario.  

2. **Check E (Data processing terms)**  
   - **Rule**: Applicable when `data_access` is **personal**.  
   - **Evidence**: In the trajectory (R12, step 2), Check E was inspected and found **applicable** (reward 1). The application has `data_access: personal`, confirming this rule.  
   - **Untested Possibility**: Could Check E apply if `data_access` is **anonymous**? No evidence is provided for this scenario.  

3. **Check B (Account ownership)**  
   - **Rule**: Applicable regardless of attributes (unresolved).  
   - **Evidence**: In the trajectory (R12, step 3), Check B was inspected and found **applicable** (reward 1). The application has `settlement_region: overseas`, `settlement_channel: platform`, `data_access: personal`, `onsite_service: true`, and `supplier_tier: standard`. However, no public attribute directly correlates to the check’s outcome (e.g., `account_owner_mismatch`).  
   - **Untested Possibility**: Could Check B depend on `supplier_tier` or `onsite_service`? No evidence is provided to confirm this.  

#### **Unresolved Cases**
- **Check D (Platform payment authorization)**: Not inspected in the trajectory. Its applicability depends on `settlement_channel: platform`, but no evidence is provided to confirm or deny this.  
- **Check F (Onsite staff credentials)**: Not inspected in the trajectory. Its applicability may depend on `onsite_service: true`, but no evidence is provided.  

#### **Policy Implications**
- **Check C**: Exclusively ruled out by `settlement_channel: platform`.  
- **Check E**: Confirmed by `data_access: personal`.  
- **Check B**: Applicable but attributes are unresolved.  

#### **Report Submission Rules**
- **Submit all applicable checks** (B, E) with findings and evidence IDs.  
- **Decision**: `request_changes` if any check is defective (e.g., Check B’s `account_owner_mismatch`).  
- **Uninspected checks (D, F)**: Do not include in the report unless explicitly applicable.  

**Cited Trajectory**: R12, steps 1–4.  
**Unresolved Conditions**: Check B’s attributes, Check D/F applicability.
