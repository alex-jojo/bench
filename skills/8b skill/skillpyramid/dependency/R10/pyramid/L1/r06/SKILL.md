---
name: dependency-r10-r06
description: |
  Reporting-line assignment workflow with group expansion reuse
---

### Reporting-line Assignment Workflow  
**Purpose**  
Generate `mapped_rows` for reporting-line detail by loading the dictionary, indexing accounts, mapping lines, and publishing, while reusing the shared group expansion and publication mechanism.

**When to Use**  
When the deliverable requires reporting-line assignment with group expansion, assuming the dictionary is not already attached and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are not preloaded.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- No preloaded `dictionary_attached` or `account_index`  
- No preloaded `mapped_rows` or `store_totals`  

**Workflow**  
1. **Load the dictionary** (`load_dictionary`) to attach the account dictionary.  
2. **Index accounts** (`index_accounts`) to link source accounts to supplier keys.  
3. **Reuse group expansion and publication** `[reuse skill: expand-group-and-publish | when: group_expansion_needed | provides: group_expansion_and_publication]` to expand the account group.  
4. **Map lines** (`map_lines`) to assign reporting lines to original postings.  
5. **Publish** the worksheet once `mapped_rows` is generated.  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` before publishing. Publication succeeds only if the expanded group and mapped rows are valid and no prerequisites are missing for the deliverable.

**Constraints / Guardrails**  
- **No Preloaded Groups**: Assumes `account_expanded`, `period_expanded`, or `store_expanded` are not already present.  
- **Single Reuse**: The `expand-group-and-publish` skill is used only for account group expansion; other group types must use their own dedicated skills.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `mapped_rows` output and a finalized worksheet ready for submission.
