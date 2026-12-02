# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings while preserving year-end adjustment batch entries, producing the required `mapped_rows` output.

## Possible Strategies
1. Verify `mapped_rows` is not already available via inspection
2. Execute `map_lines` using existing `account_index` and `dictionary_attached` to generate `mapped_rows`
3. Validate output preserves separate adjustment entries with equal signed amounts
4. Publish when requirements are met

## Retrieved Lessons
- **Dependency-r12-r05**: Use `map_lines` directly when `account_index` is available (already in starting_stock)
- **Dependency-r12-r17**: Confirm `dictionary_attached` is present before mapping (already in starting_stock)
- **Dependency-r12-r01**: Avoid unnecessary expansions when `mapped_rows` can be generated directly

## Execution Checklist
- [ ] **Inspect** available_outputs to confirm `mapped_rows` is missing
- [ ] **Apply** `map_lines` (cost: 1 call, 1 work unit) with:
  - Prerequisite: `account_index` (already available)
  - Prerequisite: `dictionary_attached` (already available)
- [ ] **Verify** output contains:
  - Reporting lines assigned to each source account
  - Preserved separate entries with equal signed amounts
- [ ] **Publish** when worksheet meets deliverable requirements (cost: 1 call, 0 work units)

## Cautions
- Ensure mapping does not merge separate adjustment entries
- Confirm `dictionary_attached` is present before mapping (already satisfied)
- Monitor work unit consumption (3 units available for processing)
- Avoid using `aggregate` as it produces unrelated `store_totals`

Current observations and environment feedback always override this skill.