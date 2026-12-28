---
name: multi-select-pr02-r03
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks  
Based on the trajectory, the following rules govern the applicability of each check, derived from the observed rewards and outcomes. Each check is a Boolean function of at most two public attributes.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The first valid inspection (reward 1) confirms it applies regardless of attributes.  
- **Unresolved**: No public attributes directly influence this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when `supplier_tier` is **standard**.  
- **Evidence**: The reward 1 indicates it applies in this case (supplier_tier = "standard").  
- **Unresolved**: No other attributes (e.g., `data_access`, `onsite_service`) are tied to this check in the trajectory.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Not required when `data_access` is **none**.  
- **Evidence**: The reward 0 indicates it does not apply here (data_access = "none").  
- **Untested Possibility**: Could depend on `settlement_channel` (direct) or `settlement_region` (domestic), but the trajectory does not confirm this.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Not required when `settlement_channel` is **direct**.  
- **Evidence**: The reward 0 confirms it does not apply here (settlement_channel = "direct").  
- **Untested Possibility**: Could depend on `settlement_region` (domestic) or `data_access`, but the trajectory does not confirm this.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Not required when `data_access` is **none**.  
- **Evidence**: The reward 0 indicates it does not apply here (data_access = "none").  
- **Untested Possibility**: Could depend on `supplier_tier` (standard) or `onsite_service`, but the trajectory does not confirm this.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Not required when `onsite_service` is **false**.  
- **Evidence**: The reward 0 confirms it does not apply here (onsite_service = false).  
- **Untested Possibility**: Could depend on `data_access` or `settlement_channel`, but the trajectory does not confirm this.  

---

### Key Inferences  
- **Always Required**: Checks A and B are consistently required in the observed scenario.  
- **Ruled Out**: Checks C, D, E, and F are excluded based on specific attribute values (e.g., `data_access = none`, `settlement_channel = direct`).  
- **Unresolved**: The applicability of checks C, D, E, and F may depend on untested combinations of attributes (e.g., `settlement_region`, `supplier_tier`).  

### Procedure for New Applications  
1. **Check A**: Always include.  
2. **Check B**: Include if `supplier_tier` is "standard".  
3. **Check C**: Exclude if `data_access` is "none".  
4. **Check D**: Exclude if `settlement_channel` is "direct".  
5. **Check E**: Exclude if `data_access` is "none".  
6. **Check F**: Exclude if `onsite_service` is false.  

**Decision**: If all checks are applied and findings are consistent, approve. If any finding is defective, request changes.  

---  
**Cited Trajectory**: R03 (steps 1–7).  
**Unresolved Cases**: Applicability of checks C, D, E, and F may depend on unobserved attribute combinations.
