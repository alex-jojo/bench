---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Validation Steps
1. **Inspect state after every operation**: Use `inspect` to verify available outputs and remaining resources before critical operations like expansions.
2. **Verify group exposure before expansion**: Confirm groups are explicitly exposed through prior operations (e.g., `expand_*` tools) before attempting expansions. Expansions only apply to outermost remaining groups.

### Dependency Validation
Before executing `load_dictionary`, verify `account_index` exists via `index_accounts`. Use `inspect` to confirm available_outputs contain prerequisites.

### Prioritization Strategy
1. Always check required prerequisites (e.g., `dictionary_attached`) before operations like `expand_store`.
2. Complete `dictionary_attached` before expanding period/store groups.
3. Focus on foundational operations (e.g., indexing) early.

### Critical Workflow Steps
1. **Verify prerequisites**: Before applying any tool, check `available_outputs` contains required inputs (e.g., `source_rows` for `map_lines`). Use `inspect` to confirm.
2. **Complete processing chain**: After mapping, immediately call `aggregate` to produce `store_totals`. Never skip steps.
3. **Publish only when ready**: Confirm `store_totals` exists in `available_outputs` before calling `publish`.


## New Section

## Critical Output Sequence
1. Load dictionary first (`load_dictionary`) to establish account mappings.
2. Expand store groups (`expand_store`) before mapping lines.
3. Map lines (`map_lines`) only after expansion completes.
4. Publish exclusively when all required outputs (e.g., `store_totals`, `mapped_rows`) are present in `available_outputs`.


### Critical Warnings
⚠️ Do not:
- Skip expansion checks or alter index/load_dictionary/map_lines sequence
- Process without inspecting initial state
- Reverse mapping/aggregation order
- Apply `map_lines`/`aggregate` if `source_rows` already exist in `base_worksheet`
- Use tools with missing prerequisites