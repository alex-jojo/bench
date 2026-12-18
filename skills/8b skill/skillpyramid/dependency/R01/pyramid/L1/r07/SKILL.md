---
name: dependency-r01-r07
description: |
  Generate store totals with group expansion and mapping
---

# Generate Store Totals

## Purpose
Produce `store_totals` by expanding required groups, mapping lines, and aggregating data.

## When to Use
When the deliverable requires grouped totals (`store_totals`) and the base worksheet lacks expanded groups.

## Inputs / Expected Context
- `source_rows` for initial data
- `account_index` for mapping references
- Expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) if available

## Workflow
1. **Load Dictionary** (`load_dictionary`) to establish mapping references.  
2. **Expand Account** ([reuse skill: expand-group | when: account expansion needed | provides: account_expanded]) to expose account group.  
3. **Map Lines** (`map_lines`) to assign reporting lines to postings.  
4. **Aggregate** (`aggregate`) to compute totals using mapped data.  
5. **Publish** (`publish`) the finalized worksheet.  

## Verification
Confirm `store_totals` appears in `available_outputs` and matches deliverable requirements. Check that all required expansions (e.g., `account_expanded`) are present before mapping.

## Constraints / Guardrails
- **Single Expansion**: Only one group can be expanded per call. Sequential calls required for multiple groups.  
- **Prerequisite Check**: Ensure `load_dictionary` completes before expansion.  
- **No Redundancy**: Reapplying `expand-group` on an already expanded group voids the candidate.  

## Output
The `store_totals` deliverable with expanded groups and mapped reporting lines.
