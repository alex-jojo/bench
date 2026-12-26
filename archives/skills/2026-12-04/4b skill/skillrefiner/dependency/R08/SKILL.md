name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Apply expansion tools (expand_period, expand_account, expand_store) in sequence to generate required grouping keys for publication
- Ensure prerequisite outputs (e.g., source_rows, account_index) are available before attempting publication
- Mandatory use of 'load_dictionary' as the first tool in the workflow
- Use 'inspect' to verify available outputs and remaining resources before proceeding with processing
- 'load_dictionary' must be called before any tool that requires the dictionary to be attached (e.g., 'map_lines', 'aggregate')
- 'aggregate' can only be applied after 'map_lines' has successfully produced 'mapped_rows'
- Explicitly call expand_store before publication if store_expanded is a required output

## Guardrails
- Check if target account/store group is exposed before applying expand_account/expand_store
- Verify 'dictionary_attached' before using 'index_accounts' or 'map_lines'
- Do not assume store_expanded can be derived through aggregation/mapping
- Do not assume dictionary_attached can be achieved without explicitly calling load_dictionary
- Do not apply expand_period standalone when it requires account/period expansion as prerequisites