---
name: dependency-r10-r17
description: |
  Provisional Skill: **Index Accounts Before Mapping, Avoid Premature Aggregation**
---

### Provisional Skill: **Index Accounts Before Mapping, Avoid Premature Aggregation**

**Supported Rules & Observations**  
- **Indexing accounts** (`index_accounts`) is required to generate `account_index`, a prerequisite for mapping lines (`map_lines`). This was confirmed in trajectory **R17**, where `index_accounts` succeeded (Step 2), enabling subsequent operations.  
- **Aggregation** (`aggregate`) **must be avoided before mapping**. In R17, attempting `aggregate` immediately after indexing caused a permanent void (Step 4), suggesting aggregation depends on `mapped_rows` (which requires `map_lines`) or other untested prerequisites.  
- **Publication** requires `mapped_rows` (the target output). The failed attempt in R17 did not complete this step, implying mapping must precede publication.  

**Untested Possibilities**  
- Whether `map_lines` alone (without aggregation) satisfies the deliverable. The task requires "reporting-line detail," which may only need `mapped_rows`, not `store_totals` from aggregation.  
- If `aggregate` could succeed after `map_lines` (e.g., for supplementary totals), though this remains untested.  

**Unresolved Cases**  
- The exact dependency graph between `map_lines` and `aggregate` is unclear. A single example (R17) cannot confirm whether aggregation is optional or mandatory.  
- Whether `inspect` could have revealed missing prerequisites (e.g., missing `mapped_rows`) before attempting `aggregate`.  

**Applicability**  
This skill applies to tasks requiring `mapped_rows` as the deliverable. Avoid `aggregate` unless `store_totals` is explicitly required. Always index accounts first, then map lines, and inspect prerequisites before aggregation.  

**Cited Trajectory**: R17 (failed attempt to aggregate before mapping).

## Workflow
1. [reuse skill: index-accounts-for-account-index | when: generating account_index | provides: account_index]
2. Confirm `account_index` appears in `available_outputs`.
3. Proceed to `map_lines` only after verifying `account_index` is available.
4. Avoid applying `aggregate` until `mapped_rows` is confirmed in `available_outputs`.

## Constraints / Guardrails
- Requires `source_rows` and `dictionary_attached` to be available in the worksheet before applying `index_accounts`.
- Fails if prerequisites are missing (e.g., `dictionary_attached` not attached or `source_rows` not expanded).
- Aggregation (`aggregate`) must never be applied before `mapped_rows` is confirmed.
