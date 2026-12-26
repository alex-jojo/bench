---
name: dependency-r12-r06
description: |
  Provisional Skill: Reporting-line Assignment Workflow
---

### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned, **index_accounts** → **load_dictionary** → **map_lines** is a necessary sequence. This produces `mapped_rows`, enabling publication.  

**Applicability:**  
- **Required Output:** `mapped_rows` (explicitly named in the work order).  
- **Prerequisites:** `source_rows` (supplied in starting_stock), and no prior `account_index` or `dictionary_attached` (initially missing).  
- **Observations from R06:**  
  - `index_accounts` creates `account_index` (step 1).  
  - `load_dictionary` attaches the account dictionary (step 2).  
  - `map_lines` generates `mapped_rows` (step 3).  
  - `publish` succeeds once `mapped_rows` is available (step 4).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Could `expand_account` or `expand_period` be required if `source_rows` lacked account/period details?  
  - Might `inspect` be needed to confirm prerequisites before `map_lines`?  
- **Evidence-Ruled-Out Possibilities:**  
  - **No need for `aggregate`** (target is `mapped_rows`, not `store_totals`).  
  - **No need for expansions** (`account_expanded`, etc., were already in starting_stock).  

**Alternative Explanations:**  
- If `account_index` or `dictionary_attached` were pre-existing, steps 1–2 could be skipped.  
- If `map_lines` failed, `inspect` might reveal missing prerequisites (e.g., incomplete `account_index`).  

**Trajectory Reference:**  
- **R06** confirms the 3-step workflow (index → load → map) achieves the deliverable with minimal calls.
