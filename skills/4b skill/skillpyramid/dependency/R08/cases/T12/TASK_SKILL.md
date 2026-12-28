# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings while preserving year-end adjustment batch entries, including equal signed amounts. Requires hierarchical grouping (account → store) and dictionary-based line mapping.

## Possible Strategies
1. Expand account group to materialize `account_expanded`.
2. Use `load_dictionary` to ensure account dictionary alignment (already attached per starting stock).
3. Apply `map_lines` to assign reporting lines to original postings.
4. Validate `mapped_rows` contains preserved year-end adjustments and correct line assignments.
5. Publish when all requirements are met.

## Retrieved Lessons
- **Hierarchical grouping**: Expand account before store to ensure proper mapping (hierarchical-group-expansion-and-processing-for-publication).
- **Dictionary alignment**: Verify `dictionary_attached` matches account structure (hierarchical-grouping-and-processing-for-publication).
- **Preservation constraints**: Avoid overwriting year-end adjustments (dependency-r08-r20).

## Execution Checklist
1. **Expand account group** (`expand_account`) to generate `account_expanded` (required for line mapping).
2. **Confirm dictionary alignment**: Check `dictionary_attached` matches account structure (no action needed if already attached).
3. **Map lines** (`map_lines`) to assign reporting lines to original postings.
4. **Validate output**: Ensure `mapped_rows` includes:
   - Original postings with correct reporting lines.
   - Year-end adjustment batch entries (preserved, equal signed amounts).
5. **Publish** (`publish`) when all criteria are satisfied.

## Cautions
- **Do not overwrite year-end adjustments**: Ensure `map_lines` does not alter signed amounts or batch entries.
- **Order matters**: Expand account before store to avoid candidate voiding (group-expansion-sequence-for-publication).
- **Single-use processing**: Reapplying `expand_account` or `map_lines` voids the candidate.
- **Publication validation**: Confirm `mapped_rows` meets requirements before submission (dependency-r08-r10).

Current observations and environment feedback always override this skill.