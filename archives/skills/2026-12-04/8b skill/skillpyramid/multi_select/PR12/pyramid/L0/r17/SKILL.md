---
name: multi-select-pr12-r17
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Supported Rules**  
1. **Check A (Entity identity)**  
   - **Applicability**: Required if `data_access` is `none`.  
   - **Evidence**: In trajectory R17, `data_access` was `none`, and Check A was inspected (reward 1).  
   - **Unresolved**: No evidence for other `data_access` values (e.g., `anonymous` or `personal`).  

2. **Check B (Account ownership)**  
   - **Applicability**: Required if `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R17, `supplier_tier` was `premium`, and Check B was inspected (reward 1).  
   - **Unresolved**: No evidence for `standard` tier applications.  

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Evidence**: In trajectory R17, `onsite_service` was `true`, and Check F was inspected (reward 1).  
   - **Unresolved**: No evidence for `false` values.  

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**: May depend on `settlement_channel` (e.g., `direct`).  
- **Check D (Platform payment authorization)**: May depend on `settlement_channel` (e.g., `platform`).  
- **Check E (Data processing terms)**: May depend on `data_access` (e.g., `none` or `personal`).  

#### **Rules Ruled Out**  
- **Check C, D, E**: Not inspected in R17, so their applicability conditions are not confirmed.  
- **Check A, B, F**: Confirmed to apply under observed conditions, but no generalization to other scenarios.  

#### **Procedure for New Applications**  
1. **Inspect applicable checks** based on the following rules:  
   - Check A if `data_access` is `none`.  
   - Check B if `supplier_tier` is `premium`.  
   - Check F if `onsite_service` is `true`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**: Approve if all applicable checks pass; request changes if any findings are defective.  

#### **Citations**  
- Trajectory R17, steps 1–3: Check A, B, F were inspected and rewarded (1).  
- Trajectory R17, step 4: Report submitted with "approve" decision.  

#### **Limitations**  
- Rules are provisional and based on a single example.  
- Other conditions for Checks C, D, E, and non-observed attributes (e.g., `settlement_region`, `settlement_channel`) remain unresolved.
