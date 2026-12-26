workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Mandatory Initialization**: Load dictionary (`load_dictionary`) before any account indexing or mapping operations. Confirm `source_rows` availability from starting_stock before proceeding.
2. **Group Expansion Order**: Expand outermost groups first (store → period → account) to unlock hierarchical data access. Validate output availability via `inspect` before expanding nested groups.
3. **Prerequisite Guardrails**: 
   - Require `store_expanded` before period/account expansion
   - Ensure `dictionary_attached` and `source_rows` exist before mapping/aggregate steps
   - Avoid premature expansions without verifying required outputs
4. **Processing Flow**: 
   - Index accounts (`index_accounts`) after dictionary attachment
   - Map lines (`map_lines`) only when both index and source rows are available
   - Aggregate (`aggregate`) exclusively for store-level totals when explicitly required
5. **Termination Condition**: Publish only when all deliverable prerequisites (mapped_rows, store_expanded, dictionary_attached) are confirmed via inspection.

### Failure Prevention
- **Blockchain Pattern**: Never apply operations with missing prerequisites (e.g., mapping without index_accounts)
- **Single-Use Enforcement**: Reuse only completed outputs; avoid redundant expansions or processing steps
- **Validation First**: Use `inspect` to verify output availability before proceeding to next operations