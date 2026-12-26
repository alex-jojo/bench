---
name: multi-select-pr12-r05
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Supported Rules**
1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Trajectory R05 (Step 1) applied Check A with reward 1, indicating it is always applicable. The mismatch finding ("subject_identity_mismatch") confirms the check is triggered regardless of attributes.  
   - **Attributes**: Not directly tied to public attributes (e.g., supplier name/credential are not listed in fact definitions, but the check is universally applied).

2. **Check B (Account ownership)**  
   - **Applicability**: Required when **entity IDs match**.  
   - **Evidence**: Trajectory R05 (Step 2) applied Check B with reward 1. The finding "consistent" occurred when applicant_entity_id and account_owner_entity_id were equal (U1 = U1).  
   - **Attributes**: Not explicitly tied to public attributes (entity IDs are not in fact definitions), but the check is triggered by internal consistency.

3. **Check E (Data processing terms)**  
   - **Applicability**: Required when **data_access is anonymous**.  
   - **Evidence**: Trajectory R05 (Step 3) applied Check E with reward 1. The finding "consistent" occurred when all three terms (purpose limitation, access control, deletion) were present. The application’s `data_access` is "anonymous", aligning with this rule.  
   - **Attributes**: Depends on `data_access` being "anonymous".

#### **Unresolved Cases**
- **Checks C, D, F**: No evidence from R05 to infer rules.  
  - **Check C (Direct settlement documents)**: Not inspected.  
  - **Check D (Platform payment authorization)**: Not inspected.  
  - **Check F (Onsite staff credentials)**: Not inspected.  

#### **Excluded Possibilities**
- **Check A**: Not tied to settlement_region/platform (e.g., overseas/platform in R05).  
- **Check B**: Not tied to supplier_tier or onsite_service (standard/false in R05).  
- **Check E**: Not tied to settlement_channel (platform in R05).  

#### **Procedure for New Applications**
1. **Inspect Checks A, B, E** first due to established rules.  
2. For **Check A**, always inspect.  
3. For **Check B**, inspect if entity IDs match (internal consistency).  
4. For **Check E**, inspect if `data_access` is "anonymous".  
5. For **Checks C, D, F**, infer rules from additional trajectories (not resolved here).  

#### **Citations**
- **Check A**: R05, Step 1 (reward 1).  
- **Check B**: R05, Step 2 (reward 1).  
- **Check E**: R05, Step 3 (reward 1).  

**Note**: This skill is provisional and assumes no further data. Unresolved checks require additional trajectories for rule inference.
