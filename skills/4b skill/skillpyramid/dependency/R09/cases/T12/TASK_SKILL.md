# Ledger Close Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment batch entries in a work order context.

## Possible Strategies
1. Verify that `source_rows` is available in available_outputs. If not, derive it from `base_worksheet` via expansion or mapping.
2. Apply `map_lines` using `account_index` and `dictionary_attached` to generate `mapped_rows`.
3. Ensure year-end adjustments are preserved by avoiding overwrites.
4. Publish when `mapped_rows` is successfully generated.

## Retrieved Lessons
- **tool-based-data-expansion-mapping**: Follow a structured workflow of expanding data groups, loading dictionaries, and mapping lines.
- **dependency-r09-r10**: Expand period and account groups, load dictionary, and map lines to ensure `mapped_rows` is generated.
- **dependency-r09-r05**: Use `load_dictionary` and `expand_account` to enable `map_lines` for reporting line assignment.

## Execution Checklist
1. **Check for `source_rows`**: If missing, derive it from `base_worksheet` (e.g., via expansion or mapping).
2. **Apply `map_lines`**: Use `account_index` and `dictionary_attached` to assign reporting lines to source accounts.
3. **Verify `mapped_rows`**: Confirm it is generated and matches deliverable requirements.
4. **Publish**: Submit the worksheet when `mapped_rows` is present and prerequisites are met.

## Cautions
- Avoid reapplying `map_lines` if already performed, as it voids the candidate.
- Ensure year-end adjustments are not overwritten during mapping.
- If `source_rows` is missing, the task cannot proceed without generating it via expansion or mapping.
- Check that `account_expanded` and `period_expanded` are available to support accurate line assignment.