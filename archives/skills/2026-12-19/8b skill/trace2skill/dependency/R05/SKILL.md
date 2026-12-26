---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Core Processing Steps
1. **Load dictionary first**: Attach account dictionary (`load_dictionary`) before expansions or mappings
2. **Expand outermost groups first**: Open `store_expanded`/`period_expanded` before nested groups
3. **Map immediately before publication**: Use `map_lines` to generate `mapped_rows` when deliverables require reporting lines
4. **Aggregate after expansions**: Run `aggregate` only after all required expansions (e.g., `store_expanded`, `account_expanded`) complete
5. **Validate state continuously**: Use `inspect` after each critical operation to verify outputs like `dictionary_attached` or `mapped_rows`

### Mandatory Expansion Sequence
- Always expand `store_expanded` → `period_expanded` → `account_expanded` to comply with outermost group rules
- Skip expansions unless grouping is explicitly required for deliverables

### Pre-Publishing Validation
1. Confirm `mapped_rows` and `store_totals` exist via `inspect` before calling `publish`
2. Ensure all prerequisites (e.g., `account_index`, `source_rows`) are available
3. Never skip operations producing required outputs for final deliverables


### Dependency Warnings
- Never apply operations with missing prerequisites (e.g., `map_lines` requires `dictionary_attached`)
- Reuse completed outputs but never reprocess already applied tools
- Avoid redundant expansions (e.g., `expand_store`) unless grouping is explicitly required for deliverables


## Learning objective

## Verification Pattern
Inspect worksheet state after:
- Loading critical outputs (e.g., dictionary, `source_rows`)
- Applying transformations (e.g., expansions, mappings)
- Before final submission
This prevents redundant operations and ensures dependencies are met. Always check `available_outputs` before executing dependent tools.