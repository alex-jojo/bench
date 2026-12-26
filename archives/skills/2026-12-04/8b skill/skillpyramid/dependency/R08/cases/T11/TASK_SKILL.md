# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial Data Preparation: Deliver original postings with period, store, source account, and signed amount by expanding required groups and mapping lines.

## Possible Strategies
Expand account and store groups sequentially, then map lines to original postings using available outputs. Verify worksheet meets deliverable requirements before publishing.

## Retrieved Lessons
- Use `expand_account` and `expand_store` to unlock source data when `source_rows` is unavailable.
- Map lines to original postings using `map_lines` after group expansions.
- Ensure group expansions follow outermost remaining group rules to avoid voiding the candidate.

## Execution Checklist
1. **Confirm Period Expansion**: Verify `period_expanded` is available (already in starting_stock).
2. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` (outermost remaining group).
3. **Expand Store Group**: Apply `expand_store` to generate `store_expanded` (outermost remaining group).
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
5. **Verify Output**: Confirm `mapped_rows` contains period, store, source account, and signed amount for each original posting.
6. **Publish**: Submit worksheet via `publish` once `mapped_rows` meets deliverable requirements.

## Cautions
- **Group Order**: Expanding non-outermost groups voids the candidate. Ensure `account_expanded` and `store_expanded` are outermost.
- **Prerequisite Check**: This skill assumes `account_expanded` and `store_expanded` are missing from `available_outputs`. If present, skip expansion.
- **Output Mapping**: `mapped_rows` may be the actual deliverable if `source_rows` is not directly available. Verify contents before publishing.
- **Resource Limits**: Use remaining calls (4) and work units (2) efficiently. Each tool use costs 1 call; mapping and publication cost 0.
Current observations and environment feedback always override this skill.