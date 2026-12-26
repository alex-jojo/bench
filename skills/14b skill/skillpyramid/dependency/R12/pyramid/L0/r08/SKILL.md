---
name: dependency-r12-r08
description: |
  Provisional Skill: Expanding Key Groups for Source Rows
---

### Provisional Skill: Expanding Key Groups for Source Rows

**Supported Rule**:  
Expanding the account, store, and period groups (`expand_account`, `expand_store`, `expand_period`) is necessary to generate the `source_rows` required for the deliverable "Deliver one original posting per row with its period, store, source account and signed amount." This sequence was sufficient to enable successful publication in trajectory **R08**.

**Applicability**:  
- **Observations**: In **R08**, `source_rows` became available only after expanding all three groups (`account`, `store`, `period`), which were initially missing. The publication succeeded immediately after these expansions, indicating they fulfilled the deliverable's requirements.  
- **Resource Use**: The steps used 3 work units (out of 7 allocated) and 3 calls, aligning with the optimal efficiency of 1.0 for this task.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., reordering expansions, using `map_lines` or `aggregate` earlier) or combinations with other tools (e.g., `load_dictionary`, `index_accounts`) are not ruled out. This trajectory did not test these variations.  
- **Limitations**: A single example cannot confirm that these expansions are *always* required. For instance, if `source_rows` were already present in the base worksheet, skipping expansions might be valid. However, the evidence here rules out omitting these steps in this specific case, where `source_rows` were initially missing.

**Key Takeaway**:  
In scenarios where `source_rows` are not preloaded, expanding the account, store, and period groups is a critical path to meet the deliverable. However, other configurations may exist and require further testing.
