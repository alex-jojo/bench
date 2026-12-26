workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Mandatory Initialization**: Load dictionary explicitly before any mapping operations (load_dictionary → index_accounts → map_lines). Verify dictionary_attached exists before index_accounts.
2. **Group Expansion Priority**: Expand outermost remaining exposed groups (store/period/account) only when required by downstream operations or when no other outputs exist. Validate output availability via inspection before publication.
3. **Prerequisite Enforcement**: Ensure source_rows and account_index exist before applying map_lines; confirm mapped_rows is generated before using aggregate. Avoid redundant expansions or tool calls.
4. **Minimal Processing**: Perform only missing operations. Use inspection to verify worksheet state before publication.

### Guardrails
- Prevent index_accounts calls without dictionary_attached
- Avoid redundant load_dictionary when dictionary_attached is already present
- Require explicit verification of expansion prerequisites (e.g., expand_store before accessing store-level data)