---
name: multi-select-pr02-r04
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Confirmed Applicability Rules**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - *Evidence*: In trajectory R04, `settlement_channel` was "platform," and check D was inspected (reward 1).  
   - *Untested possibility*: Could depend on other attributes (e.g., `settlement_region`), but no conflicting data exists here.

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `onsite_service == true`.  
   - *Evidence*: In trajectory R04, `onsite_service` was true, and check F was inspected (reward 1).  
   - *Untested possibility*: Could depend on `supplier_tier`, but no data contradicts this rule.

3. **Check E (Data Processing Terms)**  
   - **Inapplicable if** `data_access == "anonymous"`.  
   - *Evidence*: In trajectory R04, `data_access` was "anonymous," and check E was inspected but rewarded 0 (reward 0 indicates inapplicability).  
   - *Untested possibility*: Could depend on `supplier_tier` or `onsite_service`, but this case rules out `data_access == "anonymous"` as a sufficient condition.

#### **Unresolved Cases**
- **Check A (Entity Identity)**  
  - *Observation*: Inspected (reward 1) in trajectory R04, but no explicit attribute dependency is evident.  
  - *Possibility*: May always apply or depend on unobserved attributes (e.g., `supplier_tier` or `settlement_region`).  
  - *Ruled out*: Not dependent on `data_access` (since `data_access` was "anonymous" and check A applied).

- **Check B (Account Ownership)**  
  - *Observation*: Inspected (reward 1) in trajectory R04, but no explicit attribute dependency is evident.  
  - *Possibility*: May always apply or depend on unobserved attributes (e.g., `supplier_tier`).  
  - *Ruled out*: Not dependent on `settlement_channel` (since `settlement_channel` was "platform" and check B applied).

- **Check C (Direct Settlement Documents)**  
  - *Observation*: Not inspected in trajectory R04.  
  - *Possibility*: May depend on `settlement_channel == "direct"` or `settlement_region`, but no data exists to confirm or refute.

#### **Procedure for Applying Rules**
1. **Determine applicability** for each check based on the rules above.  
2. **Inspect checks** in any order, prioritizing those with confirmed rules (e.g., D and F).  
3. **Submit a report** with all applicable checks, findings, and evidence IDs.  
4. **Decision**: Use `request_changes` if any applicable check has a defective finding (e.g., check F’s invalid qualification).  
5. **Preserve alternatives**: For unresolved checks (e.g., A, B, C), inspect them if additional data becomes available.  

#### **Citations**
- **Check D**: Trajectory R04, step 3 (reward 1).  
- **Check F**: Trajectory R04, step 2 (reward 1).  
- **Check E**: Trajectory R04, step 4 (reward 0).  

This skill is provisional and must be validated against additional trajectories to confirm or refine rules.
