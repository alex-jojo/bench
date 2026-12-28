# Source Posting Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet hierarchies to deliver source postings with period, store, source account, and signed amount metadata.

## Possible Strategies
1. Expand store and account groups to materialize grouping metadata.
2. Map source lines to reporting structure using available dictionaries.
3. Validate output format matches deliverable requirements before publication.

## Retrieved Lessons
- **Group Expansion Foundation**: Expand store and account groups to enable downstream mapping (expand_store, expand_account).
- **Mapping Logic**: Use `map_lines` to assign reporting lines after indexing and expansion.
- **Publication Criteria**: Publish when `source_rows` contains required fields (period, store, account, signed amount).

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to materialize store hierarchy.
2. **Expand Account**: Apply `expand_account` to materialize account hierarchy.
3. **Load Dictionary**: Use `load_dictionary` to attach account dictionary (if missing).
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings.
5. **Validate Output**: Use `inspect` to confirm `source_rows` contains period, store, account, and signed amount fields.
6. **Publish**: Submit worksheet for delivery when `source_rows` meets requirements.

## Cautions
- Avoid reapplying operations already performed by the supplier (e.g., `expand_period` if already expanded).
- Verify field mappings before publication to ensure metadata accuracy.
- Single-use processing (e.g., `expand_account`) cannot be reapplied after voiding.
- Use `inspect` to confirm all required outputs are present before publication.

Current observations and environment feedback always override this skill.