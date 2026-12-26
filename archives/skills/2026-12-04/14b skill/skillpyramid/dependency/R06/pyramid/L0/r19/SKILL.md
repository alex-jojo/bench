---
name: dependency-r06-r19
description: |
  Provisional Skill: Store Expansion for Source Access
---

### Provisional Skill: Store Expansion for Source Access

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to expose `source_rows` when the worksheet initially lacks them. This action is valid when the store group is exposed and unexpanded, as observed in trajectory R19 (step 2). The operation successfully added `source_rows` and `store_expanded` to available outputs, indicating this is a reliable prerequisite for downstream processing.

**Applicability**:  
This rule applies when the worksheet is missing `source_rows` and the store group is exposed but unexpanded. The expansion is single-use and irreversible, so it must be performed before any operations dependent on `source_rows` (e.g., `map_lines`, `index_accounts`).

**Unresolved Cases**:  
- **Untested Possibility**: Whether `source_rows` are required for the `index_accounts` operation (trajectory R19 did not attempt this step).  
- **Evidence-Ruled-Out**: The trajectory confirms that publication fails without the required output `account_index`, which was never generated. This rules out publication as a valid terminal action until the index is built, regardless of `source_rows` availability.

**Alternative Explanations**:  
The failure in R19 might have been due to missing prerequisites for `index_accounts` (e.g., unattached dictionary via `load_dictionary` or incomplete mapping). These dependencies were not tested, so their necessity remains unresolved.  

**Observations**:  
- Trajectory R19 (step 2): `expand_store` successfully produced `source_rows`.  
- Trajectory R19 (step 4): `publish` failed because `account_index` was missing, despite `source_rows` being present.
