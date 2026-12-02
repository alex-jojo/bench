name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- When required_output specifies an expansion (e.g., 'period_expanded'), apply the corresponding expand tool (expand_period) directly before publication
- For mapped_rows deliverables, index_accounts must be called before map_lines, and index_accounts must be explicitly called after expand_account
- aggregate tool requires store_expanded and period_expanded to be present
- load_dictionary only if dictionary_attached is not already present
- map_lines requires account_expanded and dictionary_attached to be present
- Always verify prerequisite outputs (e.g., source_rows for map_lines, dictionary_attached for index_accounts) before tool execution

## Guardrails
- Do not apply expand_store without confirming store group exposure
- Do not attempt expand_account without verifying account group exposure
- Do not load dictionary when dictionary_attached is already present
- Do not apply map_lines without account expansion or dictionary attachment
- Do not use aggregate without expanding store/period groups first