---
name: dependency-r06-r06
description: |
  Provisional Skill: Reporting-line Assignment Workflow
---

### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rules:**  
- **Sequence Requirement:** To deliver original postings with reporting lines (`mapped_rows`), the steps `load_dictionary` → `index_accounts` → `map_lines` → `publish` are necessary and sufficient when starting from a base worksheet with pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and `source_rows`.  
- **Resource Sufficiency:** Success depends on having ≥4 work units (as in trajectory R06, which used 3 units for processing and 1 for publication).  

**Applicability:**  
- This sequence applies when the worksheet already contains `source_rows` and expanded groups (as per `starting_stock` in R06).  
- `load_dictionary` and `index_accounts` are prerequisites for `map_lines`, which directly produces the required `mapped_rows`.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative paths (e.g., reordering expansions or using `inspect` mid-flow) are untested here.  
- **Evidence-Ruled-Out Cases:** Operations like `aggregate` or expanding groups (`expand_account`, etc.) are unnecessary here because the required output (`mapped_rows`) does not depend on them (trajectory R06 succeeded without them).  

**Caveat:** A single trajectory cannot confirm this is the *only* valid path. Other configurations (e.g., missing `source_rows` or different resource counts) might require adjustments.  

**Trajectory Reference:** R06 (terminal task_success with 4/4 steps correct).
