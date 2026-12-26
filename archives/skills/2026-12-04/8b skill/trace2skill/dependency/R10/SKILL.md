# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Principles
- **Dependency Sequence**: Expand core groups (store → period → account) first; perform index-building (`index_accounts`) before mapping (`map_lines`), and mapping before aggregation (`aggregate`).
- **Prerequisite Validation**: Verify `dictionary_attached` before mapping, confirm `account_index` before `map_lines`, and check `store_expanded` before aggregation. Use `inspect` after each operation.
- **Efficient Expansion**: Reuse pre-expanded groups from starting_stock; avoid redundant expansions unless required.
- **Direct Output Generation**: Use specialized tools (e.g., `load_dictionary`) when outputs match deliverables. Prioritize `publish` immediately after target outputs (e.g., `mapped_rows`).
- **Minimal Processing**: Expand groups only when outputs are prerequisites. Validate all required outputs (e.g., `mapped_rows`, `store_totals`) before publishing.

## Workflow Steps
1. Verify initial state with `inspect`
2. Expand required groups in order (store → period → account)
3. Build indexes (`index_accounts`) for mapping
4. Map lines with `map_lines` using indexes
5. Aggregate results (`aggregate`) for final output
6. Publish immediately upon achieving deliverables

## Best Practices
- Target direct outputs (e.g., `store_expanded`) instead of intermediate steps
- Validate available_outputs before processing dependencies
- Reuse completed outputs to minimize calls
- Always inspect after critical operations (expansion, mapping)

## Reference
See [workflow-patterns.md](references/workflow-patterns.md) and [dependency-patterns.md](references/dependency-patterns.md) for examples


## File references/dependency-patterns.md

## Dependency Pattern Examples
### Success Pattern: Expand-Index-Map Flow
1. Expand period/account groups to unlock indexing.
2. Use `index_accounts` to build supplier record links.
3. Map lines with `map_lines` after prerequisites are met.
### Edge Case: Preloaded Outputs
Always check `available_outputs` first—e.g., use `store_expanded` directly if present.

## File references/workflow-patterns.md

### Direct Output Targeting
Task: Generate `store_expanded`
Action: Apply `expand_store` directly. No mapping/aggregation needed.

### State Verification
After expansion, use `inspect` to confirm output exists before proceeding.

### Expansion Order
Expand store → period → account to unlock nested data.

### Immediate Publication
If deliverable is a single expansion, complete with one `expand_*` call and `publish`.

