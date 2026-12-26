---
name: group-expansion-for-key-materialization
description: |
  Use the appropriate expand_* tool to materialize a group key (store, period, or account) on the worksheet as a prerequisite for downstream operations.
---

# Group Expansion for Key Materialization  

## Purpose  
Provide a reusable abstraction for expanding a specific group (store, period, or account) to unlock its key data for subsequent processing steps.  

## When to Use  
When the required deliverable explicitly demands a materialized group key (e.g., `store_expanded`, `period_expanded`, or `account_expanded`) and the worksheet lacks it initially.  

## Inputs / Expected Context  
- A worksheet with the target group type (store, period, or account) exposed but not yet materialized.  
- No pre-existing output for the required group key in `available_outputs`.  

## Workflow  
1. Identify the required group key from the deliverable (e.g., `store_expanded`).  
2. Apply the corresponding `expand_*` tool (e.g., `expand_store`, `expand_period`, or `expand_account`).  
3. Confirm the generated output (e.g., `store_expanded`) becomes available in `available_outputs`.  

## Verification  
Check that the required group key (e.g., `store_expanded`) is present in `available_outputs` after the expand operation.  

## Constraints / Guardrails  
- This pattern applies only when the deliverable requires a specific group key and no nested expansion dependencies exist.  
- Avoid reapplying expansion tools if the target key is already in `starting_stock`.  

## Output  
A worksheet with the specified group key (e.g., `store_expanded`) materialized, enabling downstream operations like mapping, aggregation, or dictionary attachment.
