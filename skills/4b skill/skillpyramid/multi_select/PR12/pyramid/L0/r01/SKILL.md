---
name: multi-select-pr12-r01
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules Based on Public Attributes**  
Each check is a Boolean function of at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

1. **Check B (Account ownership)**  
   - **Applicable when**: `onsite_service` is `true` **and** `supplier_tier` is `standard`.  
   - **Evidence**: In trajectory `R01`, `onsite_service` is `true` and `supplier_tier` is `standard`, so Check B was applied.  

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Evidence**: In trajectory `R01`, `settlement_channel` is `platform`, so Check D was applied.  

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is `anonymous`.  
   - **Evidence**: In trajectory `R01`, `data_access` is `anonymous`, so Check E was applied.  

**Unverified Possibilities**  
- **Check A (Entity identity)**: Not tested in this trajectory. Its applicability may depend on attributes like `supplier_tier` or `settlement_region`, but no evidence is provided.  
- **Check C (Direct settlement documents)**: Not tested. Its applicability could depend on `settlement_region` or `settlement_channel`, but no evidence is provided.  
- **Check F (Onsite staff credentials)**: Not tested. Its applicability may relate to `onsite_service` or `supplier_tier`, but no evidence is provided.  

**Rules Ruled Out in This Case**  
- **Check A**: Not applicable in this trajectory, but this does not rule out general applicability.  
- **Check C**: Not applicable here, but this does not confirm it is always or never required.  
- **Check F**: Not applicable here, but this does not confirm it is always or never required.  

**Procedure for Applying Rules**  
1. For each check, evaluate the two relevant public attributes from the application's profile.  
2. Apply the check if the attributes meet the derived conditions (e.g., `settlement_channel` is `platform` for Check D).  
3. Submit the report with findings and evidence IDs for all applicable checks, even if defects are found.  

**Citation**  
- Trajectory `R01` (Step 1: Check B, Step 2: Check D, Step 3: Check E).  
- Public attributes: `onsite_service: true`, `supplier_tier: standard`, `settlement_channel: platform`, `data_access: anonymous`.  

**Final Decision**  
Use the derived rules to determine applicability. For new applications, inspect all checks based on their attributes, and submit a report with findings and evidence IDs for applicable checks.
