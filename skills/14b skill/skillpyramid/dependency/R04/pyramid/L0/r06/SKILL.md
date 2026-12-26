---
name: dependency-r04-r06
description: |
  Provisional Skill: Reporting Line Assignment Workflow
---

### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **index_accounts** must first link source accounts to supplier keys, **load_dictionary** must attach the account dictionary, and **map_lines** must assign reporting lines to source postings.  
- **Publish** only after `mapped_rows` is available and all prerequisites are satisfied.  

**Applicability:**  
- This sequence applies when the worksheet includes `source_rows` and requires mapping to reporting lines. The trajectory confirms that `index_accounts`, `load_dictionary`, and `map_lines` are necessary steps here.  

**Unresolved Cases:**  
- Whether `load_dictionary` is always required (e.g., if the dictionary is already attached via `starting_stock`).  
- Whether alternative paths (e.g., skipping expansions) could achieve the same result if `account_expanded`/`period_expanded`/`store_expanded` are not needed.  

**Evidence from Trajectory R06:**  
- Observations confirm that `index_accounts` (step 1), `load_dictionary` (step 2), and `map_lines` (step 3) were required to produce `mapped_rows`, which enabled successful publication (step 4).  
- The evidence **rules out** the need for `aggregate` or expansions (`expand_account`, etc.) in this case, as they were not used.  
- A single example (R06) cannot establish that these steps are universally required, but they are **sufficient for this task**.  

**Alternative Explanations:**  
- If `dictionary_attached` were already present in `starting_stock`, `load_dictionary` might be skipped.  
- If `account_index` were precomputed, `index_accounts` could be omitted. However, the trajectory shows these steps were needed here.
