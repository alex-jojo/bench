---
name: dependency-r08-r07
description: |
  Deliver store_totals by reusing expand-group for store expansion, then mapping lines, aggregating, and publishing
---

# Provisional Skill: Store Totals Delivery

## Purpose  
Deliver `store_totals` by reusing the `expand-group` operation for store expansion, then mapping lines, aggregating, and publishing. This workflow ensures all prerequisites are met for publication.

## When to Use  
- When the target deliverable is `store_totals`.  
- When the worksheet lacks the expanded store group output (`store_expanded`) and the group is the outermost remaining group.  

## Inputs / Expected Context  
- The worksheet must not already contain `store_expanded` in `available_outputs`.  
- The group must be the outermost remaining group to avoid voiding the candidate.  
- `source_rows` and `account_index` (from `starting_stock`) must be preloaded.  

## Workflow  
1. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to produce `dictionary_attached`.  
2. **Expand Store Group**: [reuse skill: expand-group | when: expand store group | provides: store_expanded] to open the store group.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
4. **Aggregate**: Use `aggregate` to generate `store_totals` from `mapped_rows`.  
5. **Publish**: Submit `store_totals` for publication once all prerequisites are satisfied.  

## Verification  
- Confirm `store_expanded` is present in `available_outputs` after expansion.  
- Ensure `mapped_rows` and `store_totals` are available before publication.  
- Validate no irreversible failures occurred during expansion or aggregation.  

## Constraints / Guardrails  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the store group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `store_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill only handles store group expansion; it does not perform mapping, aggregation, or publication.  

## Output  
- The `store_totals` deliverable, ready for publication.
