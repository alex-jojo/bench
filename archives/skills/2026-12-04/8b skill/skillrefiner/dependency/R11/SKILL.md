workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Dependency Chain Enforcement**: Execute operations strictly in this order: `dictionary_attached → index_accounts → account_index → map_lines → mapped_rows → aggregate → store_totals`.
2. **Prerequisite Validation**: Before expanding groups or aggregating, use `inspect` to confirm all required outputs (e.g., `dictionary_attached`, `account_index`) are present.
3. **Direct Output Prioritization**: When a required output is missing, first check if any available tool directly produces it (e.g., `expand_account → account_expanded`) before initiating dependency chains.
4. **Expansion Guardrails**: Expand account/period/store groups **only after** `index_accounts` is complete and `inspect` confirms source_rows are accessible.
5. **No Redundant Operations**: Avoid calling `load_dictionary` after `dictionary_attached` exists; do not execute `map_lines` or `aggregate` without `mapped_rows`.
6. **Publish Only When Ready**: Submit the worksheet only when all deliverable prerequisites (e.g., `store_totals`) are explicitly met and `inspect` verifies completeness.

### Failure Prevention
- **Block Invalid Paths**: `index_accounts` requires `dictionary_attached` to be present in available_outputs.
- **Prevent Premature Aggregation**: `aggregate` cannot execute until `map_lines` completes `mapped_rows`.
- **Avoid Unnecessary Expansions**: Expand groups only if their outputs (e.g., `account_expanded`) are required for subsequent processing.

### Inspection Protocol
- Use `inspect` before: expansions, aggregations, and any operation with unmet prerequisites.
- Verify outputs like `source_rows` are correctly generated before mapping or aggregation.