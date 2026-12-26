---
name: dependency-r04-r10
description: |
  Provisional Skill: **Account and Period Expansion with Dictionary Load Enables Mapping for Reporting Lines**
---

### Provisional Skill: **Account and Period Expansion with Dictionary Load Enables Mapping for Reporting Lines**

**Supported Rules & Applicability**  
- **Prerequisite Sequence**: To produce `mapped_rows`, first apply [reuse skill: expand-group-for-output-materialization | when: group expansion for prerequisite data | provides: account_expanded/period_expanded] to unlock `account_expanded` and `period_expanded`. Then load the account dictionary (`load_dictionary`). These steps ensure the necessary structural and reference data are available before mapping.  
  - *Evidence*: Trajectory R10 successfully used this sequence (steps 1–3) to unlock `source_rows` and `dictionary_attached`, enabling `map_lines` (step 4) to generate `mapped_rows`.  
- **Publication Trigger**: Once `mapped_rows` is present, `publish` completes the order.  
  - *Evidence*: R10’s step 5 confirmed `publication_accepted` after `mapped_rows` was generated.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Alternative orders (e.g., loading the dictionary before expanding groups) are not ruled out by this evidence. The trajectory does not test whether `load_dictionary` could precede `expand_account`/`expand_period`.  
- **Ruled Out**: Applying `map_lines` without prior `expand_account`/`expand_period` or `load_dictionary` would fail due to missing prerequisites (per public instructions).  

**Unresolved Cases**  
- Dependency on `store_expanded` in starting_stock: The trajectory reused this pre-supplied output but did not test whether `expand_store` would be required if it were missing.  
- Work unit constraints: The trajectory had sufficient work units (7) to complete steps. If work units were limited, earlier steps might be skipped, but this scenario was not tested.  

**Cited Trajectory**: R10 (terminal task_success, 5/5 steps correct).  
**Key Observation**: `mapped_rows` is the deliverable, and its production depends on unlocking `source_rows` via `expand_period` and reference data via `load_dictionary`.  

**Preserved Alternatives**: Other workflows (e.g., reordering expansions or using different grouping keys in `aggregate`) remain untested but are not excluded by this evidence.
