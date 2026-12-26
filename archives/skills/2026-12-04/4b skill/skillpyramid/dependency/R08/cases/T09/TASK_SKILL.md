# Source Posting Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the base worksheet to deliver source postings with period, store, source account, and signed amount fields by mapping original entries to reporting lines and validating deliverables.

## Possible Strategies
1. Expand the store group to generate `source_rows` (required for mapping).
2. Load the account dictionary to enable mapping of source accounts to supplier records.
3. Map lines to assign reporting lines to original postings.
4. Validate that all required fields (period, store, source account, signed amount) are present in `source_rows`.
5. Publish the worksheet once all prerequisites are met.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential application of tools (expand_store → load_dictionary → map_lines → publish) to materialize required outputs.
- **dependency-r08-r10**: Reporting-line assignment requires `expand_store`, `load_dictionary`, and `map_lines` in sequence.
- **dependency-r08-r05**: `expand_store` is critical for exposing `source_rows`, which are needed for mapping.

## Execution Checklist
1. **Expand Store Group**: Apply `expand_store` to expose `source_rows` (required for mapping).
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (prerequisite for `map_lines`).
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
4. **Validate Fields**: Confirm `source_rows` contain period, store, source account, and signed amount.
5. **Publish**: Submit the worksheet for publication once all required outputs are present.

## Cautions
- **Avoid Redundant Expansions**: Do not apply `expand_account` or `expand_period` unless explicitly required by the dataset.
- **Work Unit Conservation**: Use minimal tool calls to preserve work units for critical steps.
- **Single-Use Processing**: Reapplying tools (e.g., `expand_store` after it’s already been used) voids the candidate and ends the order.
- **Publication Criteria**: Only publish when `source_rows` contain all required fields and no single-use violations occur.

Current observations and environment feedback always override this skill.