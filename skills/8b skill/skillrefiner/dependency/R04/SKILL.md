workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Direct Expansion Path**: If required_output is a group expansion (store_expanded, account_expanded, period_expanded) or account_index, apply the corresponding expand_* or index_accounts tool directly **only after verifying** 'dictionary_attached' is present via inspect. This avoids candidate_void errors from missing prerequisites.
2. **Mandatory Dictionary Chain**: Load_dictionary → map_lines → aggregate (if needed) is an immutable sequence. map_lines requires both 'dictionary_attached' and 'source_rows' to exist, verified through inspect before execution.
3. **Prerequisite Guardrails**: Before any processing tool, use inspect to confirm outputs from starting_stock are available. Reapplying tools to existing outputs voids the candidate and ends the order.
4. **Expansion Precedence**: Group expansions (expand_store, expand_account, expand_period) may occur **only after** ensuring 'dictionary_attached' is present and 'source_rows' are available for mapping if needed.