# Account Index Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by expanding the store group to expose `source_rows`, then applying `index_accounts`, with a prerequisite check for `dictionary_attached` via reuse reference.

## Possible Strategies
1. Confirm `source_rows` is available via `expand_store` if missing.
2. Apply `index_accounts` to produce the required `account_index`.
3. Validate output completeness before publication.

## Retrieved Lessons
- **dependency-r08-r06** confirms that dictionary attachment is a prerequisite for indexing operations, though not explicitly required in this task.
- **dependency-r08-r15** validates that `source_rows` must be available before executing `index_accounts`.
- **dependency-r08-r08** demonstrates that expanding groups (like `expand_store`) is necessary to unlock `source_rows`.

## Execution Checklist
1. **Inspect** the worksheet to confirm `source_rows` is missing (initially_missing_outputs includes `source_rows`).
2. **Execute `expand_store`** to expose `source_rows` (required for `index_accounts`).
3. **Apply `index_accounts`** to generate `account_index` (produces the required output).
4. **Publish** the worksheet when `account_index` is available in `available_outputs`.

## Cautions
- Ensure `source_rows` is available before invoking `index_accounts`; missing `source_rows` voids the candidate.
- Dictionary attachment (`dictionary_attached`) is not explicitly required for this task, but its absence may affect downstream operations if needed.
- Work unit limits (2) require careful sequencing of operations to avoid exhausting resources before completion.

Current observations and environment feedback always override this skill.