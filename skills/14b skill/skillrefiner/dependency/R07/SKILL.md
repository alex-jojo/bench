---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories, prioritizing prerequisite validation and output reuse while following the public task/tool interface.

## Reinforced Rules
1. **Direct Expansion for Deliverables**: When the deliverable requires [X]_expanded (e.g., period_expanded, account_expanded), use the corresponding expand_[X] tool directly as the minimal path to fulfillment. Confirm publication only after the specific required output is present in available_outputs.

2. **Prerequisite Validation**: Before applying any processing step, verify all prerequisites are met (e.g., expanded groups, attached dictionaries, or prior outputs) by inspecting available_outputs. Use existing outputs from starting_stock or prior steps to minimize redundant processing.

3. **Dependency Chains**: Follow explicit dependency chains (e.g., index_accounts → map_lines → aggregate for store_totals) to ensure required inputs are present before applying subsequent operations.

## Mandatory Guardrails
- **Inspect First**: Always use the 'inspect' tool to verify prerequisites for an operation are present in available_outputs before attempting to apply it.
- **Expansion Prerequisites**: Explicitly validate expansion prerequisites (e.g., exposed groups) and ensure required processing steps (index_accounts, map_lines) are completed before attempting publication.