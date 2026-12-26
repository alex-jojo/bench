---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Efficiency and Dependency Rules
1. Always check `available_outputs` first to skip redundant operations
2. Never apply operations with missing prerequisites (e.g., mapping before period expansion)
3. Avoid irrelevant operations like `expand_account` unless required by deliverable
4. Prioritize early publication if deliverables are already satisfied


## Output Validation Checkpoints
- [ ] Confirm `account_index` exists before mapping operations
- [ ] Validate `period_expanded` is present before aggregation
- [ ] Ensure `mapped_rows` and `store_totals` are available before `publish`
- [ ] Use `inspect` to verify all deliverables are complete


## Resource Management
- 3 processing steps (index, map, aggregate) consume 3 work units
- Inspection/publication cost 0 work units
- Avoid unnecessary expansions (store/period) unless required by deliverable
- Monitor remaining work units and calls to prevent resource exhaustion


## Critical Workflow Sequence
1. **Load dictionary first**: Execute `load_dictionary` to attach the account dictionary before indexing or mapping.
2. **Index accounts next**: Run `index_accounts` to create `account_index`, required for mapping.
3. **Expand groups strategically**: Expand store → account → period groups sequentially to unlock `source_rows`.
4. **Map lines after prerequisites**: Apply `map_lines` only after dictionary, index, and period expansion are complete.
5. **Aggregate and publish**: Use `aggregate` to create `store_totals`, then call `publish` after verifying `source_rows` is available.


## Initial Inspection and Prerequisite Validation
1. Use `inspect` to confirm initial state contains required prerequisites (dictionary_attached, base_worksheet) and available_outputs match expectations.
2. Verify work units and remaining calls during inspection to avoid resource exhaustion.
3. Check if deliverable is already satisfied using `inspect` before processing.
