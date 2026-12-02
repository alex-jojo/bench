name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Perform expand_store first to generate store_expanded
- Follow with expand_period to generate period_expanded
- Then perform expand_account to generate account_expanded
- Publish only after all three expansions are completed
- Apply tools in the minimal required order to generate the target output
- Use starting_stock groups (e.g., account_expanded, period_expanded) when available to avoid unnecessary expansions
- Ensure prerequisite outputs (e.g., dictionary_attached, account_index) are generated before downstream operations

## Guardrails
- Require 'inspect' operation before attempting any 'expand_*' tool to verify group exposure status
- 'index_accounts' tool requires 'dictionary_attached' to be present before execution
- 'map_lines' is the only allowed tool for producing 'mapped_rows'; 'aggregate' is prohibited in this context
- 'load_dictionary' must be explicitly called before 'index_accounts' (even if logically required)
- 'expand_account' alone is insufficient; 'index_accounts' must be applied after account expansion

## Special Cases
- When deliverable requires 'mapped_rows', workflow must include 'load_dictionary', 'index_accounts', and 'map_lines' in sequence
- Account expansion alone does not meet publication requirements; 'index_accounts' is mandatory