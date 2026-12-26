---
name: multi-select-pr11-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R18)**

**Check A: Entity identity**  
- **Observed Condition**: Applied when the applicant's name matches the credential name.  
- **Public Attributes**: Not directly tied to the five public attributes (no name fields in attributes).  
- **Unresolved**: Policy requires checks to depend on public attributes, but this check's applicability is unclear without further data.  

**Check B: Account ownership**  
- **Observed Condition**: Applied in this case (reward = 1).  
- **Public Attributes**: No direct attribute link.  
- **Unresolved**: No other data to determine dependency on attributes like `supplier_tier` or `settlement_channel`.  

**Check F: Onsite staff credentials**  
- **Observed Condition**: Applied when `onsite_service = true`.  
- **Public Attributes**: Depends on `onsite_service`.  
- **Evidence**: Reward = 1 in this trajectory (onsite_service = true).  

**Unresolved Checks (C, D, E)**  
- **Check C (Direct settlement documents)**: No inspection in this trajectory.  
- **Check D (Platform payment authorization)**: No inspection in this trajectory.  
- **Check E (Data processing terms)**: No inspection in this trajectory.  

#### **Procedure for Applying Rules**
1. **Inspect Check F** if `onsite_service = true`.  
2. **Inspect Check A** and **Check B** if their conditions are met (e.g., name match, entity ID alignment).  
3. **Skip Checks C, D, E** unless additional data links them to public attributes.  
4. **Submit Report** with findings for applicable checks. If all applicable checks are "consistent," decide `approve`.  

#### **Unresolved Cases**
- **Check A and B**: No clear dependency on public attributes. Requires more data to confirm.  
- **Checks C, D, E**: No evidence of applicability in this trajectory.  

#### **Citations**
- Trajectory R18: Steps 1–4 (checks A, B, F applied; reward = 1 for each).  
- Public attributes: `onsite_service = true` triggered Check F.  

**Note**: This skill is provisional. Further data is needed to confirm rules for Checks A, B, C, D, E.
