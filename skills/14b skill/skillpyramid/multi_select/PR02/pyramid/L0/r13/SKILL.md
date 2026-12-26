---
name: multi-select-pr02-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from Trajectory R13)
1. **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform**.  
   - *Evidence*: In R13, `settlement_channel: platform` triggered a successful inspection (reward 1).  
   - *Rule*: `check_D_applies ↔ settlement_channel == "platform"`.

2. **Check E (Data processing terms)** applies when `data_access` is **personal**.  
   - *Evidence*: In R13, `data_access: personal` triggered a successful inspection (reward 1).  
   - *Rule*: `check_E_applies ↔ data_access == "personal"`.

#### Unresolved Conditions
- **Checks A (Entity identity) and B (Account ownership)**: No attribute conditions are discernible from this trajectory. Their applicability may depend on other attributes (e.g., `supplier_name` or `account_owner_entity_id`), but these are not part of the five public attributes. Further data is required to infer rules.  
- **Checks C (Direct settlement documents) and F (Onsite staff credentials)**: Not inspected in this trajectory.  
  - *Check C* might apply if `settlement_channel` is **direct**, but this is untested here (current `settlement_channel: platform`).  
  - *Check F* might apply if `onsite_service` is **true**, but this is untested here (`onsite_service: false`).

#### Policy Constraints
- Each check depends on **at most two attributes** from the set:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- **No check is universally required**; applicability is conditional.  
- A **single example cannot establish "always" or "never" rules**. For instance, check D applies here due to `settlement_channel: platform`, but this does not rule out other conditions (e.g., `settlement_region: domestic`).

#### Procedure for Applying Rules
1. **Identify attributes** from the application profile.  
2. **Apply observed rules**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "personal"`, inspect **Check E**.  
3. **For unresolved checks** (A, B, C, F), defer to additional data or assume inapplicable unless new evidence emerges.  
4. **Submit report** with findings for applicable checks. If any finding is defective, request changes.  

#### Notes
- **Uninspected checks** (C, F) are **not ruled out**; their conditions may be triggered by different attribute combinations.  
- **Material validity** (e.g., defective documents) does not affect applicability rules.  
- **Example**: In R13, checks A, B, D, E were applicable due to their respective attributes, while C and F were untested.  

This skill is provisional and must be refined with additional trajectories.
