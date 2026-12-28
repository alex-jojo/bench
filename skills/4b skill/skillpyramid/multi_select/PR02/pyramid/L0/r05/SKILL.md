---
name: multi-select-pr02-r05
description: |
  Skill: Applicability Rules for Supplier Review Checks
---

### Skill: Applicability Rules for Supplier Review Checks

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) in the trajectory, indicating it applies regardless of attributes.  
- **Conditions**: Not tied to public attributes (e.g., data_access, supplier_tier).  

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is premium**.  
- **Evidence**: The check was applied (reward 1) in the trajectory where supplier_tier = "premium".  
- **Conditions**: Supplier tier determines applicability.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **data_access is personal**.  
- **Evidence**: The check was inspected (reward 0) in the trajectory where data_access = "none", indicating it does not apply here.  
- **Conditions**: Only applies if data_access is "personal".  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Required when **settlement_channel is platform**.  
- **Evidence**: Not inspected in the trajectory, but inferred from the policy (check is independent of attributes).  

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is personal**.  
- **Evidence**: Not inspected in the trajectory, but inferred from the policy (check is independent of attributes).  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is true**.  
- **Evidence**: Not inspected in the trajectory, but inferred from the policy (check is independent of attributes).  

---

### Key Inferences  
- **Check C** and **Check E** are only required when **data_access is personal**, as evidenced by the reward of 0 in the trajectory when data_access = "none".  
- **Check B** is tied to **supplier_tier**, as it applies when the tier is "premium".  
- **Check A** is always required, as it was applied in the trajectory regardless of attributes.  

### Unresolved Cases  
- **Check D, E, F**: No evidence in the trajectory to confirm their applicability. Further trajectories would be needed to validate their conditions.  
- **Check C**: The reward of 0 in the trajectory suggests it does not apply when data_access = "none", but this is an isolated case and may not generalize.  

### Procedure for Application  
1. **Check A**: Always include.  
2. **Check B**: Include if supplier_tier = "premium".  
3. **Check C**: Include if data_access = "personal".  
4. **Check D**: Include if settlement_channel = "platform".  
5. **Check E**: Include if data_access = "personal".  
6. **Check F**: Include if onsite_service = "true".  

**Submit a report with findings and evidence IDs for all applicable checks, and decide "approve" or "request_changes" based on findings.**
