---
name: dependency-r12-r05
description: |
  Provisional Skill: **Map Lines After Dictionary Load and Period Expansion**
---

### Provisional Skill: **Map Lines After Dictionary Load and Period Expansion**

**Supported Rule**:  
To deliver original postings with reporting lines assigned to source accounts (`mapped_rows`), **load the account dictionary**, **expand the period group** (to access `source_rows`), and then apply **`map_lines`**. This sequence satisfies the required output and publication conditions, as demonstrated in trajectory **R05**.

**Applicability**:  
- **Prerequisites**:  
  - The worksheet must have `account_index` (supplied in `starting_stock`).  
  - The account dictionary must be attached (`dictionary_attached`) via `load_dictionary`.  
  - `source_rows` becomes available only after expanding the period group (`expand_period`).  
- **Critical Path**:  
  `load_dictionary` → `expand_period` → `map_lines` → `publish`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also unlock `source_rows`? The evidence does not rule this out, but trajectory R05 required `expand_period` to proceed.  
- **Alternative Explanations**: The order of `expand_period` and `load_dictionary` might be flexible, but R05’s success confirms their compatibility.  

**Evidence**:  
- Trajectory **R05** achieved `mapped_rows` by following this sequence, with no voided operations or failed publication.  
- `source_rows` was absent initially but became available after `expand_period`, confirming it as a prerequisite for `map_lines`.  

**Caution**:  
A single trajectory cannot confirm that this is the *only* valid path. Other combinations (e.g., reordering expansions) may work in different contexts.
