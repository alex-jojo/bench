---
name: group-oriented-workflow-for-worksheet-preparation
description: |
  A structured process for materializing grouped data (account, period, store) and enabling worksheet submission through indexed/mapped outputs.
---

# Group-Oriented Workflow for Worksheet Preparation  

## Purpose  
Provide a high-level framework for organizing grouped data (account, period, store) through expansion, indexing/mapping, and final publication to meet worksheet deliverables.  

## When to Use  
When preparing worksheets requiring materialized grouped data (e.g., account_expanded, period_expanded, store_expanded) and downstream processing (indexing, mapping, aggregation) to enable publication.  

## Inputs / Expected Context  
- Initial worksheet state with exposed account/period/store groups  
- Required deliverable outputs (e.g., account_expanded, store_expanded, mapped_rows, store_totals)  
- Available tools: expand_account, expand_period, expand_store, index_accounts, map_lines, aggregate, publish  

## Workflow  
1. **Materialize Grouped Data**: Expand account, period, and store groups to generate required outputs (e.g., account_expanded, period_expanded, store_expanded).  
2. **Organize Data**: Apply indexing (index_accounts) or mapping (map_lines) tools to structure data for downstream processing.  
3. **Aggregate/Map as Needed**: Use aggregation (aggregate) or mapping (map_lines) to generate final outputs (e.g., store_totals, mapped_rows).  
4. **Publish**: Submit the worksheet for delivery once all required outputs are materialized and no irreversible failures occur.  

## Verification  
- Confirm required outputs (e.g., account_expanded, store_expanded, mapped_rows) are present in available_outputs.  
- Ensure no irreversible failures (e.g., candidate_void) occurred during expansion or processing.  
- Validate publication was accepted with the final worksheet state.  

## Constraints / Guardrails  
- Expansions (expand_account, expand_period, expand_store) must be applied before indexing/mapping.  
- Irreversible operations (e.g., expand_account, index_accounts) cannot be repeated once applied.  
- Publication is only valid when all required outputs are materialized and no conflicts exist (e.g., overlapping aggregations).  

## Output  
A completed worksheet with materialized grouped data, indexed/mapped outputs, and final deliverables ready for publication.
