---
name: dependency-r07-r11
description: |
  Provisional Skill: Account Expansion Prerequisites
---

### Provisional Skill: Account Expansion Prerequisites

**Supported Rule**:  
To successfully execute `expand_account`, the worksheet must first contain `mapped_rows` (produced by `map_lines`) or `source_rows`. The trajectory shows that attempting `expand_account` without these prerequisites results in irreversible failure (candidate void).

**Applicability**:  
- **Required Precondition**: `map_lines` or `source_rows` must be present before calling `expand_account`.  
- **Observed Failure**: In trajectory **R11**, `expand_account` was called after `load_dictionary` and `index_accounts`, but without `mapped_rows` or `source_rows`, leading to voiding.  

**Unresolved Cases**:  
- The exact dependency between `source_rows`/`mapped_rows` and `expand_account` is not explicitly documented in the tool descriptions.  
- Alternative explanations (e.g., `account_index` or `dictionary_attached` being sufficient) are not ruled out by this evidence.  

**Actionable Insight**:  
Future tasks requiring `account_expanded` should prioritize verifying the presence of `mapped_rows` (via `map_lines`) or `source_rows` before invoking `expand_account`. This avoids voiding the candidate due to missing prerequisites.  

**Cited Evidence**:  
- Trajectory **R11** step 4: `expand_account` failed with irreversible failure after `index_accounts`, indicating missing prerequisites.  
- Initial missing outputs included `source_rows`, suggesting they were not present in the base worksheet.
