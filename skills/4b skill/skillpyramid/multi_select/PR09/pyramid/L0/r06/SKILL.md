---
name: multi-select-pr09-r06
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) is explicitly tied to this check.  

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent, regardless of attributes.  
- **Unresolved**: No attribute is explicitly tied to this check.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is "platform"**.  
- **Evidence**: The check was successfully inspected (reward=1) and found consistent. The application’s **settlement_channel** is "platform", aligning with the rule.  
- **Untested Possibility**: If **settlement_channel** were "direct", this check would not apply.  

#### **Uninspected Checks (C, E, F)**  
- **Check C: Direct Settlement Documents**  
  - **Unresolved**: No evidence in this trajectory. Could depend on **settlement_region** (domestic/overseas) or **settlement_channel** (direct/platform).  
- **Check E: Data Processing Terms**  
  - **Unresolved**: No evidence in this trajectory. Could depend on **data_access** (none/anonymous/personal).  
- **Check F: Onsite Staff Credentials**  
  - **Unresolved**: No evidence in this trajectory. Could depend on **onsite_service** (true/false).  

#### **Policy Notes**  
- **Always Required**: Checks A and B are universally applicable, as no attribute ties them to the five public fields.  
- **Conditional**: Check D applies only when **settlement_channel is "platform"**.  
- **Untested**: Checks C, E, F require further evidence from other trajectories to determine their applicability rules.  

#### **Procedure for New Applications**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check D**: Include if **settlement_channel is "platform"**.  
4. **Other Checks**: Inspect based on unresolved rules (e.g., Check C for **settlement_region**, Check E for **data_access**, Check F for **onsite_service**).  

#### **Cited Evidence**  
- **Trajectory R06, Step 1**: Check A applied (reward=1).  
- **Trajectory R06, Step 2**: Check B applied (reward=1).  
- **Trajectory R06, Step 3**: Check D applied (reward=1, settlement_channel="platform").  

This skill is based on the observed trajectory and cannot generalize beyond the provided evidence. Unresolved cases require additional data.
