---
name: multi-select-pr05-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory **R20**, `settlement_channel` was "direct" and the check was applicable (reward=1).  
   - **Observation**: The check's name and the condition align directly.  

2. **Check A (Entity identity)** and **Check B (Account ownership)** were applicable in this case but their conditions are **unresolved**.  
   - **Observation**: Both checks returned reward=1 in trajectory **R20**, but no attributes (e.g., `supplier_name`, `account_owner_entity_id`) were explicitly tied to their applicability. Further data is needed to determine their dependency rules.  

---

#### **Untested Possibilities**
- **Check D (Platform payment authorization)**: Not inspected in this trajectory.  
  - **Possibility**: May apply when `settlement_channel` is **platform** (opposite of Check C).  
  - **Unresolved**: No evidence to confirm or rule out.  

- **Check E (Data processing terms)**: Not inspected.  
  - **Possibility**: May apply when `data_access` is **personal** (since "none" was present here and the check was untested).  
  - **Unresolved**: No evidence to confirm.  

- **Check F (Onsite staff credentials)**: Not inspected.  
  - **Possibility**: May apply when `onsite_service` is **true** (opposite of this case).  
  - **Unresolved**: No evidence to confirm.  

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (per the task definition).  
- **No assumption** is made about checks based on names (e.g., Check C does not automatically apply to all "direct" settlements without evidence).  
- **Single example** (trajectory R20) does not establish universal rules.  

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel` is **direct**.  
2. **Inspect Checks A and B** if additional attributes (e.g., `supplier_name`, `account_owner_entity_id`) suggest relevance.  
3. **Skip Checks D, E, F** unless their conditions (e.g., `settlement_channel=platform`, `data_access=personal`, `onsite_service=true`) are met.  
4. **Submit a report** with only applicable checks and their findings/evidence IDs.  

**Note**: This skill is provisional and requires validation across multiple trajectories to confirm rules.
