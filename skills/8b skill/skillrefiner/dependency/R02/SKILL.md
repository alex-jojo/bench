workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core rules
1. **Direct expansion** - Expand period/store/account groups only if their prerequisites (load_dictionary, index_accounts, and required expansions) are confirmed via inspect. Expand directly if the deliverable is a group expansion.
2. **Minimal path** - Apply tools that produce required outputs directly when possible, but always verify prerequisite outputs exist via inspect before execution.
3. **Account-first mapping** - After index_accounts, expand_account is mandatory before map_lines. Confirm source_rows availability via inspect before mapping.
4. **Critical inspection** - Perform inspect before using tools requiring specific outputs (e.g., map_lines needs account_index and source_rows; aggregate needs mapped_rows).
5. **Expansion guardrails** - expand_store requires both account_expanded and period_expanded to be present in available_outputs.

### Failure prevention
- Never assume source_rows are available without explicit verification
- Never skip index_accounts after expand_account
- Never perform redundant expansions without confirming prerequisites
- Never apply tools with missing dependencies