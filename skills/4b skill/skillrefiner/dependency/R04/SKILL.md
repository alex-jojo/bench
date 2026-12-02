---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Perform expansion operations (expand_store, expand_account, expand_period) to generate required grouping outputs
- Load the dictionary before any mapping or aggregation steps
- Ensure required outputs (dictionary_attached, store_expanded, account_expanded, period_expanded) are available before attempting publication
- Apply 'aggregate' tool explicitly when 'store_totals' is a required output in the deliverable definition

## Guardrails
- Check if a tool's output is already present in available_outputs before attempting to apply the tool
- Require 'dictionary_attached' output to be explicitly present before allowing publication
- Validate that 'map_lines' is applied before 'aggregate' when store_totals is required

## Note
Publication requires that at least one grouping expansion (store, account, or period) has been successfully performed