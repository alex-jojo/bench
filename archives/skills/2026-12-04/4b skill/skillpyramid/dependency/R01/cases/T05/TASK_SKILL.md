# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by expanding account groups, loading dictionaries, and applying mapping tools to generate the required `mapped_rows` output.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize account data for mapping.
2. **Load Dictionary**: Attach the account dictionary to enable mapping logic.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts.
4. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **`expand_account` is required** to expose account data for mapping (dependency-r01-r05).
- **`load_dictionary` must precede `map_lines`** to ensure the dictionary is available for mapping (dependency-r01-r05).
- **`map_lines` directly produces `mapped_rows`** when prerequisites are met (dependency-r01-r05).
- **Publication is valid** when `mapped_rows` is present and the worksheet meets deliverable criteria (dependency-r01-r06).

## Execution Checklist
1. **Check Prerequisites**: Ensure `base_worksheet` and `period_expanded` are available (starting stock).
2. **Expand Account Group**: Apply `expand_account` to generate `account_expanded`.
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
4. **Map Lines**: Execute `map_lines` to produce `mapped_rows`.
5. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is confirmed.

## Cautions
- Avoid reapplying operations already performed by the supplier or during this order.
- Verify that `account_expanded` and `dictionary_attached` are present before executing `map_lines`.
- Ensure no redundant steps (e.g., unnecessary expansions) are applied.
- If `mapped_rows` is not generated, recheck prerequisite tools and retry.

Current observations and environment feedback always override this skill.