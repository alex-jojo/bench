---
name: work-order-processing-abstract
description: |
  Abstract workflow for structured data processing in work orders
---

# Work Order Processing Workflow

## Purpose
Define a standardized hierarchical workflow for processing structured data work orders, ensuring prerequisite validation and ordered execution of group expansions, dictionary attachment, mapping, and aggregation steps.

## When to Use
When executing work orders requiring structured data transformation, including account expansion, period/store grouping, dictionary mapping, and output aggregation.

## Inputs / Expected Context
- Starting stock with supplier batch data
- Required deliverable output (e.g., account_expanded, mapped_rows, store_totals)
- Available tools: expand_account, expand_period, expand_store, load_dictionary, map_lines, aggregate

## Workflow
1. **Group Expansion**: Expand necessary groups (account, period, store) to unlock source data and structural outputs
2. **Dictionary Attachment**: Load account dictionary to enable mapping operations
3. **Data Mapping**: Map source rows to reporting lines using dictionary definitions
4. **Aggregation**: Perform grouping operations only when required by deliverable
5. **Publication**: Submit worksheet after all prerequisites are satisfied

## Verification
- Confirm all required outputs are present in available_outputs
- Validate prerequisite dependencies are fulfilled before executing operations
- Ensure no redundant steps are executed

## Constraints / Guardrails
- Operations must be executed in logical sequence respecting dependencies
- Publication requires complete fulfillment of deliverable outputs
- Avoid unnecessary expansions or mappings that do not contribute to deliverable

## Output
Successfully processed work order with all required outputs published according to specification
