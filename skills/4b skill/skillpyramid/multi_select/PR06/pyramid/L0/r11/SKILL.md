---
name: multi-select-pr06-r11
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

**Checks A, B, D, E, F apply based on the following conditions:**

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required (no explicit attribute dependency in the trajectory).  
   - **Evidence**: The check was applied in the trajectory (reward 1) and found consistent.  
   - **Unresolved**: No attribute in the public definitions (supplier_tier, settlement_region, etc.) directly ties to this check.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Requires **supplier_tier = "premium"** (inferred from the trajectory, where the supplier_tier is "premium" and the check was applied).  
   - **Evidence**: The check was applied (reward 1) and found to have a mismatch (account_owner_mismatch).  
   - **Unresolved**: The check depends on an entity ID not tied to public attributes, but the supplier_tier is the only attribute in the trajectory that correlates with its application.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Requires **settlement_channel = "platform"** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Requires **data_access = "personal"** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Requires **onsite_service = true** (directly tied to the public attribute).  
   - **Evidence**: Applied in the trajectory (reward 1) and found consistent.  

**Unverified Possibility**:  
- **Check C (Direct Settlement Documents)**  
  - **Applicability**: Not tested in the trajectory. No evidence in the provided data to determine its conditions.  

**Policy Constraints**:  
- Each check depends on **at most two public attributes** (as per the task rules).  
- **Check B** is an exception, as its applicability (based on supplier_tier) is inferred from the trajectory but not explicitly tied to a public attribute.  

**Final Report Procedure**:  
1. **Inspect all checks** (A, B, D, E, F) based on the above rules.  
2. **Submit findings** with evidence IDs and decisions:  
   - If **any check finds a defect** (e.g., Check B), use `request_changes`.  
   - If all checks are consistent, use `approve`.  
3. **Include only applicable checks** in the report, with findings and evidence IDs from the trajectory.  

**Unresolved Cases**:  
- The applicability of **Check A** and **Check B** lacks explicit attribute dependencies. Further data is required to confirm their rules.  
- **Check C** remains untested and requires additional evidence.  

**Skill Output**:  
```markdown
### Supplier Review Applicability Rules

- **Check A**: Always required (no attribute dependency).  
- **Check B**: Applies if **supplier_tier = "premium"** (inferred from trajectory).  
- **Check D**: Applies if **settlement_channel = "platform"**.  
- **Check E**: Applies if **data_access = "personal"**.  
- **Check F**: Applies if **onsite_service = true**.  
- **Check C**: Unverified; no evidence in the trajectory.  

**Procedure**:  
1. Inspect checks based on the above rules.  
2. Submit findings with `request_changes` if any defect is found (e.g., Check B).  
3. Use `approve` if all checks are consistent.  
```
