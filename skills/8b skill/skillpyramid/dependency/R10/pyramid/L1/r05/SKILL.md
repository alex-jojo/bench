---
name: dependency-r10-r05
description: |
  Generate mapped rows via indexing with account group expansion and publication
---

### Provisional Skill: Mapped Rows Generation via Indexing with Reused Group Expansion

**Purpose**  
Generate mapped rows by first building an account index and reusing the atomic account group expansion and publication operation.

**When to Use**  
When the deliverable requires mapping source rows to reporting lines after establishing an account index, with account group expansion and final publication handled through a reusable atomic operation.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A `dictionary_attached` for account mapping  
- `source_rows` available for processing  

**Workflow**  
1. **Build Account Index**: Execute `index_accounts` to create the necessary linkage between source accounts and supplier records.  
2. **Reuse Group Expansion**: Trigger `[reuse skill: expand-group-and-publish | when: account expansion needed | provides: account_expanded]` to expand the account group and finalize the worksheet.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines to each original posting using the expanded account structure.  
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is complete.  

**Verification**  
Confirm `account_expanded` is available after the reuse operation, and `mapped_rows` is present before final publication.  

**Constraints / Guardrails**  
- **Single Expansion**: The reuse operation strictly handles account expansion and publication; no additional steps (e.g., period/store expansion) are supported here.  
- **No Reusability**: This skill cannot be applied to workflows requiring intermediate outputs like `store_totals` or `period_expanded`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `mapped_rows` result and a finalized worksheet ready for submission.
