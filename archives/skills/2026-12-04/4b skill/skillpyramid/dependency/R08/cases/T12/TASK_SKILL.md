# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source postings using an attached dictionary while preserving year-end adjustment entries in the worksheet.

## Possible Strategies
1. **Expand Store Context**: Use `expand_store` to expose `source_rows` if missing, ensuring access to original postings.
2. **Apply Mapping**: Use `map_lines` to assign reporting lines to source rows using the attached dictionary.
3. **Validate Output**: Confirm `mapped_rows` is generated and meets the deliverable criteria.
4. **Publish Results**: Submit the worksheet once all prerequisites are satisfied.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential tool application (expand_store → map_lines → publish) ensures structured output.
- **dependency-r08-r10**: Reporting-line assignment requires `expand_store` to expose `source_rows` and `load_dictionary` for mapping.

## Execution Checklist
1. **Check Dictionary Attachment**: Confirm `dictionary_attached` is present (already in starting_stock).
2. **Expand Store**: Apply `expand_store` to expose `source_rows` if missing (required for mapping).
3. **Map Lines**: Use `map_lines` to assign reporting lines to `source_rows` using the attached dictionary.
4. **Validate Mapped Rows**: Ensure `mapped_rows` is generated and contains all source postings, including year-end adjustments.
5. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is validated.

## Cautions
- **Preserve Year-End Entries**: Ensure mapping does not alter or overwrite year-end adjustment entries in the base worksheet.
- **Single-Use Processing**: Do not reapply `expand_store` or `map_lines` after they’ve been used, as this voids the candidate.
- **Prerequisite Checks**: Verify `source_rows` are available before applying `map_lines`; if missing, `expand_store` is mandatory.
- **Environment Feedback**: Prioritize current observations over static workflows; adjust steps if `source_rows` or `dictionary_attached` are unavailable.

Current observations and environment feedback always override this skill.