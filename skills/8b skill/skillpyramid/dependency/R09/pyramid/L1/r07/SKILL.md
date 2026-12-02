---
name: dependency-r09-r07
description: |
  Deliver store totals by leveraging group expansion and aggregation.
---

### Skill: Deliver Store Totals with Group Expansion  
**Rule**: Use the `expand-group` skill to ensure the required group expansion (e.g., `store_expanded`) is available before proceeding with mapping and aggregation. This ensures atomic reuse of the group expansion logic while maintaining the workflow for store totals.  

**Applicability**: Valid when the deliverable requires `store_totals` and the worksheet lacks the necessary expanded group (`store_expanded`). Requires confirmation via `inspect` that the group is not already expanded.  

**Workflow**:  
1. [reuse skill: expand-group | when: store expansion needed | provides: store_expanded]  
2. `load_dictionary` → attaches the account dictionary for mapping.  
3. `map_lines` → assigns reporting lines to postings, producing `mapped_rows`.  
4. `aggregate` → generates `store_totals` using grouping keys (period, store, reporting line).  
5. `publish` → submits the completed worksheet, validated by the presence of all required outputs.  

**Verification**:  
- Confirm `store_expanded` is present after the `expand-group` reuse.  
- Validate `mapped_rows` and `store_totals` are generated as expected.  

**Constraints / Guardrails**:  
- If `store_expanded` is already present, the `expand-group` reuse is skipped.  
- Fails if `dictionary_attached` is missing, preventing `map_lines`.  
- Fails if `mapped_rows` is absent, preventing `aggregate`.  

**Output**:  
- `store_totals` with grouping by period, store, and reporting line.
