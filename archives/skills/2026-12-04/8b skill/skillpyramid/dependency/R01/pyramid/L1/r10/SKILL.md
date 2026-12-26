---
name: dependency-r01-r10
description: |
  Generate mapped_rows by expanding groups and mapping lines
---

### Generate Mapped Rows

**Purpose**  
Produce `mapped_rows` by expanding necessary groups, loading the dictionary, and mapping source rows to reporting lines.

**When to Use**  
Use this skill when the deliverable requires `mapped_rows` with pre-existing `base_worksheet`, `period_expanded`, and `account_index` as starting points. It assumes no additional grouping or aggregation is needed.

**Inputs / Expected Context**  
- The worksheet contains the supplier's batch (`base_worksheet`).  
- `period_expanded` is already available.  
- `account_index` is preloaded.  
- `source_rows` are present in the worksheet.  

**Workflow**  
1. **Expand Store**: [reuse skill: expand-group-publish | when: expand store | provides: store expansion and publish]  
2. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary`.  
3. **Expand Account**: [reuse skill: expand-group-publish | when: expand account | provides: account expansion and publish]  
4. **Map Lines**: Use `map_lines` with the dictionary and expanded groups to assign reporting lines.  
5. **Publish**: Finalize the worksheet once `mapped_rows` is generated.  

**Verification**  
- Confirm `mapped_rows` is available in `available_outputs`.  
- Validate `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **No Redundancy**: Assumes `period_expanded` and `account_index` are already present.  
- **Prerequisite Check**: Requires `source_rows` to be available for `map_lines`.  
- **Single Publish**: Only one final publication is performed after mapping.  

**Output**  
- `mapped_rows` is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
