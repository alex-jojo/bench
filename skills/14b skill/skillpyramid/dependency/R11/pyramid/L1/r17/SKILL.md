---
name: dependency-r11-r17
description: |
  Skill: Mapping Precedence for Reporting-Line Assignment with Reused Indexing
---

### Skill: Mapping Precedence for Reporting-Line Assignment with Reused Indexing

**Supported Rule**:  
To deliver `mapped_rows` (assigning reporting lines to source accounts), **`map_lines` must be applied to `source_rows`** after ensuring `account_index` is available via reuse. This is a prerequisite for fulfilling the task's required output.

**Applicability**:  
- Observed in trajectory **R17**: The attempt to use `aggregate` failed because `mapped_rows` (the required output) was never generated. The `index_accounts` step completed (`account_index` produced), but `map_lines` was not executed on `source_rows`.  
- The `aggregate` tool requires `mapped_rows` as input (indirectly via dependencies), but this was missing, causing the irreversible failure.

**Untested Possibility**:  
Whether `map_lines` could have been skipped if `source_rows` were already pre-mapped by the supplier’s batch. However, the task explicitly requires assigning reporting lines, implying this step is mandatory.

**Evidence-Ruled-Out Cases**:  
- Using `aggregate` directly on `source_rows` without prior `map_lines` is invalid. The trajectory confirms this leads to `candidate_void`.  
- Publication before `mapped_rows` is completed is invalid, as the terminal outcome shows `correct_submission` was false.

**Action Plan**:  
1. [reuse skill: apply-index-accounts-tool | when: generating account index | provides: account_index]  
2. Inspect to confirm `source_rows` availability.  
3. Apply `map_lines` to `source_rows` to produce `mapped_rows`.  
4. Publish immediately if `mapped_rows` satisfies the deliverable (no further steps needed).  
5. Avoid `aggregate` unless `store_totals` is explicitly required.  

**Trajectory Reference**:  
- R17: `index_accounts` completed but `map_lines` missing; `aggregate` failed due to missing `mapped_rows`.
