# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Checks
- Confirm `account_index`, `dictionary_attached`, and expanded groups exist before processing
- Use `inspect` to validate prerequisites before each tool call
- Avoid skipping steps: missing prerequisites (e.g., `account_index`) void processing
- Direct submission is possible if `source_rows` exist without needing `mapped_rows`



## New Section

## Publication Requirements
Publish only when `store_totals` is available and work units ≥4. Validate output matches deliverable: 'Deliver original postings with reporting lines assigned to each source account'.
## Learning objective

## Critical workflow checklist
1. Inspect initial state with `inspect` to verify `starting_stock` and `available_outputs`
2. Load dictionary first (`load_dictionary`) before mapping
3. Map lines to `mapped_rows` before aggregation
4. Only expand groups when final deliverables require grouped outputs
5. Publish only when `source_rows` and required aggregations are complete
## Critical workflow sequence
1. Always complete mapping (`map_lines`), indexing (`index_accounts`), and dictionary loading (`load_dictionary`) before expansions
2. Verify `available_outputs` contains required prerequisites (e.g., `mapped_rows`, `account_index`) before calling `expand_*` tools
3. Validate group exposure status via `inspect` before expansion attempts
4. Follow: mapping → indexing → dictionary → expansion sequence for reliable results
5. Always inspect available_outputs before tool execution. Verify source_rows exists before mapping. Complete full processing chain: source_rows → mapped_rows → store_totals via aggregate. Never skip steps.
6. Failure penalty: Missing prerequisites or incomplete chains void the order. Use inspect() to confirm outputs before map_lines/aggregate.

- [output-checking](references/output-checking.md)

- [workflow-sequencing](references/workflow-sequencing.md)


## File references/output-checking.md

## Output validation rules
- Do not process outputs listed in starting_stock
- Verify outputs exist in available_outputs before applying tools
- Check for completed outputs before attempting aggregation
- Ensure all required deliverables (e.g., source_rows) are present before publishing

## File references/workflow-sequencing.md

## Tool sequencing patterns
- Mandatory order: load_dictionary → map_lines → aggregate
- Expand groups (store/period/account) only after mapping
- Never apply index_accounts if `account_index` is in starting_stock
- Use inspect after each major step to verify output progression

