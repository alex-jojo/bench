---
name: deliverable-materialization-pattern
description: |
  A high-level abstraction of the structured workflow required to generate deliverables via tool-based processing, ensuring dependencies and order constraints are respected.
---

# Deliverable Materialization Pattern

## Purpose  
A high-level abstraction of the structured workflow required to generate deliverables via tool-based processing, ensuring dependencies and order constraints are respected.

## When to Use  
When a task requires transforming a base worksheet into a deliverable through a sequence of operations involving group expansion, data indexing, line mapping, and final publication.

## Inputs / Expected Context  
- Base worksheet with pre-expanded groups (store, period, account)  
- Dictionary attachments for account indexing  
- Source rows or supplier batch data  
- Required deliverables (e.g., store_expanded, mapped_rows, store_totals)  

## Workflow  
1. **Expand Groups**: Apply `expand_store`, `expand_period`, or `expand_account` to materialize group-level data.  
2. **Index Data**: Use `index_accounts` to build batch indexes for source account mapping.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.  
4. **Aggregate/Process**: Use `aggregate` for totals or `map_lines` for detailed mappings.  
5. **Publish**: Submit worksheet when required outputs (e.g., `store_expanded`, `mapped_rows`, `store_totals`) are present.  

## Verification  
- Confirm required outputs (e.g., `store_expanded`, `account_expanded`, `mapped_rows`) are generated.  
- Validate publication occurs only when all deliverable criteria are met.  

## Constraints / Guardrails  
- Tool order must align with dependencies (e.g., indexing before mapping).  
- Single-use processing prevents irreversible voids.  
- Publication is conditional on all required outputs being materialized.  

## Output  
A validated deliverable (e.g., `store_expanded`, `mapped_rows`, `store_totals`) produced through sequential tool application.
