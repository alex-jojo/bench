workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core rules
1. **Conditional expansion**: Expand outermost groups (account/period/store) **only when required by deliverables** (e.g., account_expanded/period_expanded/store_expanded) and **after verifying no expanded group exists** in available_outputs.
2. **Sequenced processing**: Execute operations in this order: load_dictionary → index_accounts → map_lines → aggregate → publish. **Inspect** before index_accounts and aggregate to confirm prerequisites (dictionary_attached/mapped_rows).
3. **Prerequisite validation**: Check for existing outputs (dictionary_attached, account_index, mapped_rows, store_expanded) before applying operations. Do not reload_dictionary or expand groups if they already exist.
4. **Publish only when ready**: Validate all deliverable prerequisites (account_index, store_expanded, mapped_rows) are present before publishing.

### Guardrails
- Avoid redundant expansions: If account_expanded/period_expanded/store_expanded exists in available_outputs, skip expansion steps.
- Ensure load_dictionary is called **only if dictionary_attached is missing** from available_outputs.
- Do not map_lines without confirmed account_index or period_expanded existence.
- Do not aggregate without mapped_rows or store_expanded.