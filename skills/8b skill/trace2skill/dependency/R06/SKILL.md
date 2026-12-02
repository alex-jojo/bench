---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Validation Protocol
1. **Mandatory Precedence Check**: Verify `index_accounts` completes before store expansion; `load_dictionary` must precede `index_accounts`
2. **Group Expansion Rule**: Expand only outermost groups (validate via `inspect`); avoid redundant expansions
3. **Prerequisite Validation**: Confirm all outputs exist in `available_outputs` before execution
4. **Data Availability**: Assume base worksheet lacks derived outputs like `source_rows`; validate `mapped_rows` availability before publishing
5. **Critical Warning**: Skipping steps causes irreversible workflow voids

## Workflow Requirements
1. Always verify `available_outputs` before processing
2. Execute `index_accounts` before `map_lines`; `aggregate` before `publish`
3. Use `inspect()` after every operation to track progress
4. Never publish without confirming required outputs (`mapped_rows`, `store_expanded`)

## Critical Processing Sequence
1. `load_dictionary` (if missing)
2. `index_accounts`
3. `map_lines` (mandatory for `mapped_rows`)
4. `expand_store`/`expand_period` (as needed)
5. `aggregate` (if `store_expanded` exists)
6. `publish` when `mapped_rows` is present

## Validation Checklist
- Confirm `available_outputs` match starting stock
- Expand only required groups in outermost-first order
- Use `inspect` to verify prerequisites before operations
- Prioritize foundational outputs (`account_index`, `mapped_rows`) before aggregation
- Publish immediately after final output generation
