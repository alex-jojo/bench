---
name: dependency-r11-r05
description: |
  Generate mapped_rows by expanding period groups and mapping lines, reusing direct-group-expansion for period expansion.
---

# Dependency R11-R05: Period-Driven Mapping

## Purpose
Produce `mapped_rows` by first expanding period groups and then mapping lines, leveraging a reusable group expansion skill for consistent period handling.

## When to Use
When the deliverable requires `mapped_rows` and the workflow depends on period expansion to unlock `source_rows` for line mapping.

## Inputs / Expected Context
- Worksheet with supplier batch and available outputs.
- Deliverable requiring `mapped_rows` as the final output.
- Precondition: `index_accounts` must have been executed to create `account_index`.

## Workflow
1. **Index Accounts** (`index_accounts`) to create `account_index` (required for mapping).  
2. [reuse skill: direct-group-expansion | when: expand period | provides: period_expanded]  
3. **Map Lines** (`map_lines`) to produce `mapped_rows` (directly meets the deliverable requirement).  
4. **Publish** (`publish`) once `mapped_rows` is available.  

## Verification
- Confirm `period_expanded` exists after step 2 (from reused skill).  
- Validate `mapped_rows` is generated and ready for publication.  

## Constraints / Guardrails
- **Dependent on Indexing**: Requires prior `index_accounts` execution.  
- **Period-Specific**: Only valid for workflows needing period expansion to unlock `source_rows`.  
- **No Aggregation**: Assumes no need for downstream aggregation beyond mapping.  

## Output
The `mapped_rows` deliverable, produced via period expansion and line mapping, ready for publication.
