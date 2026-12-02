---
name: dependency-r01-r08
description: |
  Provisional Skill: Expanding Period, Store, and Account Groups for Source Rows
---

### Provisional Skill: Expanding Period, Store, and Account Groups for Source Rows

**Supported Rule:**  
When the required deliverable is `source_rows`, expanding the **period**, **store**, and **account** groups (via `expand_period`, `expand_store`, and `expand_account`) is sufficient to make `source_rows` available for publication. This was confirmed in trajectory **R08**, where these three expansions were performed sequentially, leading to the availability of `source_rows` and successful publication.

**Applicability:**  
This rule applies to work orders where `source_rows` is the required output and the worksheet initially lacks expanded groups for period, store, and account. The trajectory shows that these expansions are necessary to unlock `source_rows` in this context.

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether a subset of these expansions (e.g., only `expand_account` and `expand_store`) could suffice if `source_rows` depends on fewer grouping keys.  
  - Whether alternative prerequisites (e.g., `load_dictionary` or `index_accounts`) might be required in other cases where these outputs are missing.  

- **Evidence-Ruled-Out Possibilities:**  
  - The need for `map_lines` or `aggregate` in this specific case, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable `source_rows`.  

**Preserved Alternatives:**  
- Other work orders may require different sequences or combinations of expansions (e.g., if `source_rows` depends on additional grouping keys).  
- The order of expansions (e.g., `expand_account` first) might not be critical, though the trajectory used a specific sequence.  

**Cited Trajectory:**  
- **R08** established that expanding period, store, and account groups enables `source_rows` when they are initially missing.  

This skill avoids overgeneralization by acknowledging that a single example cannot define universal rules.
