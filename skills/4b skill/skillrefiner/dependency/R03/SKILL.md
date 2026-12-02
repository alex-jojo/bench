## Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Reinforced rules
- Sequence expansion of store, account, and period groups to generate required outputs
- Publish only after required expanded output (store_expanded/account_expanded/period_expanded) is available
- Apply index_accounts before map_lines or aggregate when account indexing is required
- Follow the sequence 'load_dictionary → index_accounts → map_lines' for producing 'mapped_rows'
- Apply 'load_dictionary' when 'dictionary_attached' is required

### Guardrails
- Use 'inspect' to verify exposure status and prerequisite outputs before expanding groups or applying operations
- Do not apply 'index_accounts' if 'source_rows' are already present in the worksheet
- Avoid expansions (expand_account/expand_period/expand_store) unless explicitly needed for the deliverable
- Apply 'index_accounts' only when supplier's batch is not already present in the worksheet

### Additional rules
- When deliverable requires materializing a key (store/account/period), expand the corresponding group first before publication
- 'load_dictionary' must be applied before any operation that depends on it