---
name: multi-select-pr10-r01
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### Observed Applicability Rules from Trajectory R01
1. **Check A (Entity identity)**  
   - **Applies when**: Always required?  
   - **Observation**: Applied successfully (reward=1) for this application.  
   - **Unresolved**: No evidence of conditions (e.g., supplier_tier or data_access) governing applicability.  

2. **Check B (Account ownership)**  
   - **Applies when**: Supplier_tier is "premium"?  
   - **Observation**: Applied successfully (reward=1) for this premium-tier application.  
   - **Unresolved**: No other examples to confirm dependency on supplier_tier.  

3. **Check E (Data processing terms)**  
   - **Does not apply when**: data_access is "anonymous".  
   - **Observation**: Reward=0 (inapplicable) for this application with data_access="anonymous".  
   - **Inferred rule**: Check E applies **only when** data_access="personal".  

---

#### Untested Possibilities
- **Check C (Direct settlement documents)**:  
  - **Possibility**: May apply if settlement_channel="direct" (as here).  
  - **Status**: Uninspected in this episode.  

- **Check D (Platform payment authorization)**:  
  - **Possibility**: May apply if settlement_channel="platform" (not the case here).  
  - **Status**: Uninspected.  

- **Check F (Onsite staff credentials)**:  
  - **Possibility**: May apply if onsite_service=true (not the case here).  
  - **Status**: Uninspected.  

---

#### Key Constraints
- **Single example cannot confirm always/never rules** (e.g., Check A or B might have other conditions).  
- **Evidence rules out Check E** for data_access="anonymous", but **does not confirm** its applicability for data_access="personal".  
- **Uninspected checks** (C, D, F) remain untested; their applicability depends on attributes like settlement_channel or onsite_service, but no evidence is available here.  

#### Procedure for Future Applications
1. **Check A**: Always include unless evidence contradicts.  
2. **Check B**: Include if supplier_tier="premium".  
3. **Check E**: Include **only if** data_access="personal".  
4. **Check C**: Include if settlement_channel="direct".  
5. **Check D**: Include if settlement_channel="platform".  
6. **Check F**: Include if onsite_service=true.  

**Report Decision**:  
- If any applicable check has a defective finding (e.g., Check E in this case), submit `request_changes`.  
- Otherwise, approve.  

**Cite**: Trajectory R01, steps 1–3.
