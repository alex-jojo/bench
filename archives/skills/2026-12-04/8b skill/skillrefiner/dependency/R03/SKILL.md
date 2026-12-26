workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct Expansion Rule**: If required_output is 'store_expanded', 'account_expanded', or 'period_expanded', expand the corresponding group only if not already present in available_outputs.
2. **Prerequisite Validation Rule**: Execute 'index_accounts' only after confirming 'dictionary_attached' exists in available_outputs.
3. **Conditional Expansion Rule**: Expand account/period/store groups only when starting_stock lacks the corresponding expanded group and 'account_index' is not yet available.
4. **Mapping Sequence Rule**: Perform 'map_lines' after 'index_accounts', but only if 'source_rows' exist and 'mapped_rows' are not already present.
5. **Publication Guardrail**: Publish only after verifying 'mapped_rows' meets deliverable requirements and no prerequisites are missing.

### Failure Prevention
- Avoid redundant 'load_dictionary' calls when 'dictionary_attached' is already in available_outputs.
- Do not execute 'expand_period' without first verifying 'account_expanded' or 'account_index' exists.
- Prevent 'map_lines' or 'aggregate' operations without confirming 'source_rows' or 'mapped_rows' are available.