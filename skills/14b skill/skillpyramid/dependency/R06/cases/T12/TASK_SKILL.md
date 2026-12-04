# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured worksheet processing to deliver mapped_rows with year-end adjustments preserved, using dependency checks and resource constraints.

## Possible Strategies
Follow a dependency-aware sequence: generate source_rows through expansion if missing, apply map_lines after confirming prerequisites (account_index and dictionary_attached), then publish when deliverable is complete.

## Retrieved Lessons
- **dependency-r06-r06**: Confirms that map_lines requires account_index and that load_dictionary is unnecessary when dictionary_attached is already present.
- **dependency-r06-r16**: Emphasizes that account_index must be available before invoking map_lines to avoid voiding the candidate.
- **data-preparation-output-workflow**: Provides a general framework for managing prerequisites, resource limits, and output validation in worksheet processing.

## Execution Checklist
1. **Verify source_rows availability**:
   - If missing, invoke `expand_store` to generate them (required for mapping).
   - Confirm `source_rows` appears in available_outputs.

2. **Confirm prerequisites for mapping**:
   - Ensure `account_index` (already in starting_stock) and `dictionary_attached` (already in starting_stock) are present.

3. **Apply map_lines**:
   - Execute `map_lines` to assign reporting lines to source rows.
   - Confirm `mapped_rows` is produced and matches the required output.

4. **Publish deliverable**:
   - Use `publish` when `mapped_rows` is available and year-end adjustments remain intact.
   - Ensure no work units are exhausted during processing (3 units available).

## Cautions
- Avoid reusing operations already performed by the supplier (e.g., do not reapply `expand_store` if `source_rows` already exist).
- Ensure `account_index` is available before mapping to prevent irreversible failure.
- Monitor work unit consumption to avoid exhausting resources during processing.
- Verify year-end adjustment entries remain unaltered in the final output.

Current observations and environment feedback always override this skill.