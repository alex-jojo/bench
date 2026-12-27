---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Prerequisite Validation
Before calling any processing tool, verify that all required inputs (e.g., account index, dictionary) are attached and correctly configured. For `expand_account`, confirm `account_index` and `dictionary_attached` are present.

### Tool Order
Execute indexing (`index_accounts`), dictionary loading (`load_dictionary`), and group expansions (`expand_store`, `expand_account`, `expand_period`) before mapping (`map_lines`) and aggregation (`aggregate`). Adhere to the sequence: `index_accounts` → `load_dictionary` → `expand_store` → `expand_account` → `expand_period` → `map_lines` → `aggregate` → `publish`.

### Publication Check
Before `publish`, confirm `account_expanded`, `store_expanded`, and `period_expanded` are generated and meet deliverable criteria. Do not submit until all required outputs are validated.

### Preprocessing Checks
Before applying any processing tool:
1. Inspect available_outputs to verify the output is not already present
2. Confirm the operation's prerequisite conditions are met
3. Skip operations whose outputs are already in the starting_stock



## Workflow Steps
1. Inspect initial worksheet state to confirm available outputs and target requirements
2. Load account dictionary using `load_dictionary`
3. Expand store group to generate `store_expanded`
4. Expand account group to generate `account_expanded`
5. Expand period group to generate `period_expanded`
6. Apply `map_lines` to assign reporting lines
7. Aggregate data using `aggregate` to produce `store_totals`
8. Verify all required outputs (`dictionary_attached`, `store_expanded`, `account_expanded`, `period_expanded`, `mapped_rows`, `store_totals`) are present
9. Publish only when worksheet meets deliverable criteria

## Validation Checks
- Ensure `dictionary_attached` is present before publishing
- Confirm `store_expanded` and `account_expanded` are already materialized in initial state
- Avoid applying operations already performed by supplier or during this order
- Verify `mapped_rows` and `store_totals` exist before publishing

## Key Precautions
1. Always inspect available_outputs before applying any operation
2. Verify all prerequisites exist using `inspect` tool
3. Only perform essential operations that directly contribute to the deliverable
4. Avoid assuming inputs are available; confirm through `available_outputs` list
5. Prioritize `load_dictionary` before `expand_period` to avoid candidate void errors


## Verification Before Publication

Check that all required outputs (e.g., `source_rows`, `period_expanded`) are present and correctly formatted. Use `inspect` to confirm presence of keys like `dictionary_attached` before attempting to publish.