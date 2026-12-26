---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## New Section

## Key workflow patterns
- **Group expansion order**: Always expand outermost groups (store, account, period) sequentially to ensure nested data layers are accessible.
- **Output validation**: Confirm required outputs (e.g., `source_rows`) appear in `available_outputs` before publishing.
- **Redundancy avoidance**: Use `inspect` to track output availability and skip unnecessary operations.
## Key Workflow Steps
1. **Check prerequisites**: Use `inspect` to verify `source_rows`, `mapped_rows`, and `dictionary_attached` before expanding groups. Always confirm `available_outputs` contain required dependencies before applying operations like `expand_account`.
2. **Follow data flow**: Load dictionary (`load_dictionary`), map lines (`map_lines`), and ensure mapped rows exist before expanding accounts/periods/stores.
3. **Validate outputs**: Before invoking any tool, inspect available_outputs to verify prerequisites. Never call tools already fulfilled by starting_stock. Ensure all required outputs (e.g., `mapped_rows`, `store_totals`) are present before publishing.

## Critical Workflow Requirements
1. **Required sequence**: `load_dictionary` → `index_accounts` → `map_lines` → `expand_store` → `aggregate`
2. **Irreversible check**: Confirm all outputs in `starting_stock` are available before any processing step.

## Failure Prevention
- **Do not** expand groups without first ensuring all upstream mappings and dictionary attachments are complete.
- **Do not** call `map_lines` without `source_rows` or `aggregate` before completing mapping and indexing.
- **Do not** publish until all target outputs are explicitly generated and validated.
- **Avoid redundant operations**: Skip tools that produce outputs already in `available_outputs`.


## Learning objective

## Workflow Validation
- Check `starting_stock` and target deliverable alignment
- Confirm tool dependencies are met before execution
- Avoid operations with missing prerequisites (costs work units)
- Publish only when worksheet matches requested deliverable