---
name: dependency-r12-r13
description: |
  Skill: Period Expansion Prerequisites
---

### Skill: Period Expansion Prerequisites  
**Supported Rule:** Expanding the period group (`expand_period`) requires the presence of `source_rows` or a prior mapping step (`map_lines`) to materialize the period key.  
**Applicability:** This rule applies when the worksheet lacks `source_rows` or unprocessed postings, as seen in trajectory R13.  
**Unresolved Cases:** The failure in R13 rules out direct `expand_period` use without prerequisites, but alternative paths (e.g., `map_lines` before `expand_period`) remain untested.  
**Observations:**  
- Trajectory R13 failed at `expand_period` due to missing `source_rows` (initially missing outputs included `source_rows`).  
- The sequence `inspect → expand_account → inspect → expand_period` highlights that expanding period without prior data mapping or source rows invalidates the candidate.  
- No evidence confirms or denies the necessity of `load_dictionary` or `map_lines` in this specific case.  

**Caveat:** A single failure does not confirm a universal rule; alternative workflows (e.g., loading the dictionary first) might succeed.
