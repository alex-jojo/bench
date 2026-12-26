---
name: index-accounts-map-lines
description: |
  Shared workflow for generating mapped rows via account indexing and line mapping
---

### Index-Accounts-Map-Lines Workflow

**Purpose**  
Provide a reusable atomic capability to index accounts and map source rows to reporting lines, producing `mapped_rows` as output.

**When to Use**  
Trigger this workflow when `mapped_rows` is required and `account_index`/`source_rows` are prerequisites, typically in tasks requiring reporting-line detail or aggregation preparation.

**Inputs / Expected Context**  
- `dictionary_attached` (account dictionary loaded)  
- `source_rows` (exposed via `expand_account` or similar)  

**Workflow**  
[reuse skill: index-accounts-map-lines | when: mapped_rows needed | provides: account-indexed mapped rows]  
1. Apply `index_accounts` to produce `account_index`  
2. Apply `map_lines` to assign reporting lines to source postings  
3. Output `mapped_rows`  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after both steps complete.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` and `source_rows` to be present  
- Cannot be applied if `mapped_rows` already exists  
- Avoids redundant operations by assuming no prior indexing/mapping  

**Output**  
`mapped_rows` with reporting lines assigned to source postings
