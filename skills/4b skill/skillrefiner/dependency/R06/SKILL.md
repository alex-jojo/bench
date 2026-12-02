name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Sequence: expand_account → expand_period → expand_store → publish
- load_dictionary must be first when account dictionary is required
- index_accounts must precede map_lines
- expand_store/expand_period must precede map_lines
- publish only after required outputs (store_totals/mapped_rows)

## Guardrails
- Use inspect before index_accounts/expand_period
- Do not load_dictionary if dictionary_attached is already present
- Do not apply map_lines without source_rows in available_outputs
- Do not use aggregate instead of map_lines when mapped_rows is required