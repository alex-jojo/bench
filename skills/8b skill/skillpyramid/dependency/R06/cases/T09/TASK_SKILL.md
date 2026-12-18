# Source Posting Extraction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount from a base worksheet by expanding necessary groups and publishing the result.

## Possible Strategies
1. Expand account, period, and store groups to unlock source rows (as confirmed by trajectory R08).
2. Verify group expansions are complete before attempting publication.
3. Use minimal calls (4) and work units (3) to meet resource constraints.

## Retrieved Lessons
- **dependency-r06-r08**: Expanding account, period, and store groups in sequence directly enables source_rows availability.
- **dependency-r06-r05**: Mapping requires store expansion and account indexing, but this task avoids mapping by directly accessing source_rows.
- **dependency-r06-r03**: Store expansion alone can enable publication if source_rows are nested within expanded groups.

## Execution Checklist
1. **Check Initial State**: Confirm `base_worksheet` is available and `source_rows` is missing from initially_missing_outputs.
2. **Expand Groups**:
   - Apply `expand_account` to open the account group.
   - Apply `expand_period` to open the period group.
   - Apply `expand_store` to open the store group.
3. **Verify Expansions**: Ensure all three expansions succeed (no voids from prior operations).
4. **Publish**: Use `publish` to submit the worksheet once `source_rows` is accessible via expanded groups.
5. **Resource Check**: Confirm remaining calls ≥ 1 (4 total calls used: 3 expansions + 1 publish) and work units ≥ 0.

## Cautions
- **Call Limits**: Do not exceed 5 calls (4 used in optimal path).
- **Work Units**: Avoid using more than 3 work units (3 used in optimal path).
- **Prerequisite Order**: Skipping any expansion step (e.g., omitting `expand_store`) will fail publication.
- **Redundancy**: Do not apply `map_lines` or `aggregate` if source_rows are directly accessible via expansions.

Current observations and environment feedback always override this skill.