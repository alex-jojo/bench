---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Guidelines
1. **Expansion Order**: Always expand outermost groups first using `expand_store` → `expand_period` → `expand_account`. Confirm prerequisites via `inspect` before expanding.
2. **Prerequisite Checks**: Verify `available_outputs` exists before applying tools. Build `account_index` before `load_dictionary`; never call `load_dictionary` without required outputs.
3. **Dependency Sequence**: Follow this order: expand groups → `index_accounts` → `load_dictionary` → `map_lines` → `aggregate`. Ensure `mapped_rows` exists before aggregation.
4. **Redundancy Avoidance**: Check `available_outputs` before reapplying operations. Premature `publish` or missing `mapped_rows` causes irreversible failures.
5. **Validation Steps**: Use `inspect()` to confirm outputs like `dictionary_attached` or `store_expanded` before dependent operations. Complete output chain (map_lines → aggregate) before publishing.

### Key Steps
- **Check prerequisites**: Use `inspect` to verify `source_rows` exists before `map_lines`, and confirm `mapped_rows` before `aggregate`.
- **Follow sequence**: Execute `map_lines` → `aggregate` → `publish` for totals. Avoid premature calls to `map_lines` without required inputs.
- **Validate outputs**: Always check `available_outputs` via `inspect` before applying tools with dependencies.

### Validation Checkpoints
1. **Inspect available outputs** before processing: Use `inspect` to confirm all required outputs (e.g., `account_expanded`) are present.
2. **Follow required sequence**: Expand store → period → account groups in that order.
3. **Verify completeness**: Always check for `account_expanded` before publishing.

**Critical warning**: Skipping expansion steps or publishing without validation will result in automatic rejection.

### Critical Workflow Checks
1. **Verify output requirements**: Always cross-reference `available_outputs` with the task's requested deliverables before using `publish`.
2. **Distinguish data formats**: Use `map_lines` only when `mapped_rows` are required; `source_rows` must come from initial stock or raw data.
3. **Avoid redundant steps**: Do not apply `aggregate` unless totals are explicitly requested. Unnecessary operations consume work units and obscure critical outputs.
