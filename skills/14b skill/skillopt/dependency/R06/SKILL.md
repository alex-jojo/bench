

## Prerequisite Validation
Always inspect available outputs before applying operations. For example, ensure `dictionary_attached` exists before using `map_lines`, and confirm `mapped_rows` is present before `aggregate`. Before any tool application, verify:
1. All required inputs are present in available_outputs
2. The tool has not been previously applied (to avoid voiding the candidate)

## Operation Sequencing
Follow the required workflow: `expand_*` → `map_lines` (if needed) → `aggregate` (if needed). Never skip steps that generate required intermediate outputs for the deliverable. Expand outermost groups first (e.g., `expand_store` before `expand_period`). Only expand groups that are currently exposed on the worksheet.

## Deliverable Verification
Before publishing, confirm the required output is explicitly present in `available_outputs`. For example, verify `store_totals` exists for aggregation tasks or `mapped_rows` for mapping tasks. Only publish when this condition is met, verified via `inspect()`.

## Optimization Guidelines
Prioritize expansion operations (`expand_account`, `expand_period`, `expand_store`) before other processing steps. Sequence operations to create prerequisites first (e.g., `index_accounts` before `map_lines`) for maximum work unit efficiency.
