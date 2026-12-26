---
name: dependency-r01-r20
description: |
  Provisional Skill: Expand Account to Unlock Source Rows, Avoid Unnecessary Mapping
---

### Provisional Skill: Expand Account to Unlock Source Rows, Avoid Unnecessary Mapping

**Supported Rules & Observations**  
- **Expand_account** is required to generate **source_rows** (observed in step 3: `available_outputs` included `source_rows` after expanding the account).  
- **Map_lines** and **aggregate** replace or supersede intermediate outputs:  
  - `map_lines` replaces `source_rows` with `mapped_rows` (observed in step 4: `source_rows` vanished from `available_outputs`).  
  - `aggregate` produces `store_totals` but does not restore `source_rows`.  
- **Publication fails** if the worksheet lacks the required deliverable (`source_rows`), even if other outputs (e.g., `store_totals`) are present (trajectory R20: publication rejected despite `store_totals` being available).  

**Applicability**  
- When the deliverable explicitly requires **source_rows**, prioritize `expand_account` and **avoid** `map_lines` or `aggregate` unless the deliverable explicitly demands `mapped_rows` or `store_totals`.  
- **Untested possibility**: Could `source_rows` be preserved alongside `mapped_rows`? (Not ruled out by evidence; requires testing.)  
- **Ruled-out possibility**: `source_rows` cannot be regenerated after `map_lines` is applied (trajectory R20 shows `source_rows` disappears post-mapping).  

**Unresolved Cases**  
- What if the deliverable requires both `source_rows` and `mapped_rows`? (No evidence addresses this scenario.)  
- Does `expand_account` depend on `account_index`? (Assumed valid here, but untested.)  

**Cited Trajectory**  
- R20: `expand_account` (step 3) unlocked `source_rows`, but subsequent `map_lines` (step 4) removed them, leading to failed publication.
