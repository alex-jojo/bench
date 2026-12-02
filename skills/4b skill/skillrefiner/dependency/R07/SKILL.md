workflow-dependency
---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Expand period → account → store in sequence when store_expanded is required
- Publish when account_expanded or dictionary_attached is present
- Apply index_accounts immediately when account_index is required
- Follow load_dictionary → index_accounts → map_lines → aggregate dependency chain
- Check required outputs (store_expanded, account_index) before publishing
- Validate prerequisites with inspect before tool execution

## Guardrails
- Do not reapply load_dictionary after it's already attached
- Do not apply expand_account without verifying account_expanded is required
- Do not skip index_accounts when account_index is needed
- Do not apply expand_store without ensuring store_expanded is necessary
- Require inspect call before any processing tool execution