# Reporting-Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping and Transformation: Deliver original postings with reporting lines assigned to each source account via `map_lines`, ensuring prerequisites are validated before execution.

## Possible Strategies
1. Validate worksheet state to confirm missing prerequisites (e.g., `source_rows`).
2. Expand account groups to generate `source_rows` if missing.
3. Map lines to assign reporting lines using `map_lines`.
4. Publish only after `mapped_rows` is successfully generated.

## Retrieved Lessons
- **dependency-r10-r10**: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows`.
- **inspect-and-validate-prerequisites**: Always validate worksheet state before executing operations to avoid irreversible failures.

## Execution Checklist
1. **Inspect** the worksheet to confirm available outputs and remaining resources.
2. **Validate prerequisites**:
   - If `source_rows` is missing, execute `expand_account` to generate it.
   - Skip redundant expansions (e.g., `expand_store`, `expand_period`) unless explicitly required.
3. **Execute `map_lines`** to assign reporting lines to each original posting, ensuring `source_rows` is available.
4. **Publish** when `mapped_rows` is present and meets the deliverable target.

## Cautions
- Do not execute `map_lines` without validated `source_rows` to avoid voiding the candidate.
- Avoid redundant operations like `load_dictionary` or `index_accounts` unless explicitly required by the deliverable.
- If `mapped_rows` is already present in `starting_stock`, skip all steps and publish immediately.

Current observations and environment feedback always override this skill.