workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core rules
1. **Direct expansion path**: If required_output is 'store_expanded', 'period_expanded', or 'account_expanded', execute the corresponding expand tool (expand_store, expand_period, expand_account) as first action. Verify prerequisite data availability via inspect before expanding.
2. **Mapping path**: If required_output is 'mapped_rows' or 'store_totals', load_dictionary (if not in starting_stock), then sequence index_accounts → map_lines → aggregate (if needed). Publish only when mapped_rows or store_totals are explicitly present.
3. **Prerequisite guardrail**: Always inspect available_outputs before applying processing steps that depend on prerequisite outputs. Do not assume source_rows or intermediate outputs are available.
4. **Avoid redundancy**: Skip load_dictionary if 'dictionary_attached' is in starting_stock. Do not perform expansion tools if their prerequisite groups are not already exposed.

### Failure prevention
- Never apply processing operations (expand, index, map, aggregate) without first confirming prerequisite outputs exist via inspect.
- Do not perform redundant operations (e.g., expanding a group that's already been expanded).
- Publish only when the worksheet contains the exact deliverable output named in the request.