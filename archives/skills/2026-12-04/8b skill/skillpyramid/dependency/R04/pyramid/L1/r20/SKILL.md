---
name: dependency-r04-r20
description: |
  Provisional Skill: Group Expansion and Mapping with Store Expansion
---

### Provisional Skill: Group Expansion and Mapping with Store Expansion

#### **Supported Rules**  
1. **Load Dictionary First**: Attaching the account dictionary (`load_dictionary`) is a prerequisite for subsequent operations like mapping.  
   - *Applicability*: Always required to unlock account-related mappings.  
   - *Evidence*: Trajectory R20 starts with `load_dictionary`, which enables `map_lines` and other steps.  

2. **Expand Store Group**: [reuse skill: expand-store | when: expand store group | provides: store_expanded]  
   - *Applicability*: Required to unlock store-specific outputs or prerequisites.  
   - *Evidence*: `expand_store` is a shared foundational operation used in multiple workflows (e.g., R08, R13, R18).  

3. **Expand Account and Period Groups**: Opening exposed groups (`expand_account`, `expand_period`) unlocks access to source rows and is necessary for mapping.  
   - *Applicability*: Required to generate `source_rows` or its prerequisites.  
   - *Evidence*: After `expand_account` and `expand_period`, `source_rows` appears in available outputs (step 3).  

4. **Map Lines to Generate Mapped Rows**: `map_lines` produces `mapped_rows`, which may be a prerequisite for aggregation.  
   - *Applicability*: Necessary if aggregation (`aggregate`) is required.  
   - *Evidence*: Trajectory R20 uses `map_lines` before `aggregate`, but `source_rows` was already available.  

5. **Aggregate for Totals**: `aggregate` produces `store_totals`, which is a separate deliverable.  
   - *Applicability*: Only needed if totals are explicitly required.  
   - *Evidence*: Trajectory R20 includes `aggregate`, but publication failed, suggesting it was unnecessary for the target output.  

#### **Unresolved Cases**  
- **Source Rows Availability**: `source_rows` appears in available outputs after `expand_period` (step 3), but the trajectory proceeds to `map_lines` and `aggregate`. This suggests an **untested possibility** that `source_rows` could be delivered directly after group expansions, bypassing `map_lines` and `aggregate`.  
- **Publication Rejection**: The terminal outcome indicates the submission was rejected, possibly due to missing `source_rows` or incorrect formatting. This rules out the possibility that the steps taken (including `aggregate`) were sufficient.  

#### **Alternative Explanations**  
- **Missing Prerequisite**: `source_rows` might require `map_lines` to be fully populated, even if it appears in available outputs.  
- **Order Dependency**: Aggregation (`aggregate`) could interfere with `source_rows` if it modifies the dataset.  

#### **Key Takeaway**  
The trajectory demonstrates that **group expansion** (`expand_account`, `expand_period`, and now `expand_store`) and **dictionary loading** are critical, but **additional steps** like `map_lines` and `aggregate` may be unnecessary or harmful. The rejection highlights the need to validate outputs before publication.  

**Citation**: Trajectory R20 (synthetic), observations after step 3 show `source_rows` is available post-group expansion, but publication failed after including redundant steps.
