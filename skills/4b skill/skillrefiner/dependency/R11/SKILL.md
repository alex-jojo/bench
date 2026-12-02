name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Apply the specific expand tool (expand_account, expand_store, expand_period) to generate the required group expansion output
- Publish only after the required group expansion output is available in available_outputs
- Apply 'load_dictionary' before 'index_accounts' when the deliverable requires account indexing
- Use 'index_accounts' before 'map_lines' to establish account-seller record linkage
- Sequence tool applications to ensure prerequisite outputs (e.g., 'account_index') are available before downstream operations
- Publish only when all required outputs (e.g., 'mapped_rows', 'store_totals') are generated and validated

## Guardrails
- Before publishing, explicitly inspect available_outputs to confirm all required grouping expansions (store_expanded, period_expanded) are present
- 'dictionary_attached' must be present before 'index_accounts' can be executed
- 'map_lines' requires both period_expanded and account_index as prerequisites
- All required outputs (e.g., 'account_index') must be generated and verified before publication