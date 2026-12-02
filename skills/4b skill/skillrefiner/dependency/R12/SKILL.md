name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Processing rules
- Apply expand_account → expand_store → expand_period sequence when deliverable requires period_expanded or source_rows
- Guarantee load_dictionary → map_lines → aggregate sequence for store_totals
- Check available_outputs for required outputs (as defined in required_output field) before publishing
- Avoid reapplying single-use tools when their outputs are already present in available_outputs
- Publish immediately after all prerequisites for the deliverable are satisfied

## Acceptance rules
- When the required output is produced by the correct tool (e.g., account_expanded for account expansion, store_expanded for store expansion, or account_index for indexing), publication is allowed immediately after the output is available
- When the account dictionary is supplied, the 'load_dictionary' tool must be called before any mapping or aggregation operations that depend on it