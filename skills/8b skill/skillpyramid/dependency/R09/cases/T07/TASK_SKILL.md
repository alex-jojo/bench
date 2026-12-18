# Reporting-Line Assignment via Group Expansion and Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding required groups, loading the account dictionary, and mapping original postings to reporting lines for financial reporting deliverables.

## Possible Strategies
1. Expand the account group to unlock source rows (since `account_expanded` is missing from starting_stock)
2. Load the account dictionary to establish mapping references
3. Apply `map_lines` to assign reporting lines using expanded groups and dictionary data
4. Validate `mapped_rows` availability before publication

## Retrieved Lessons
- **Group Expansion Priority**: Account expansion is critical as `account_expanded` is missing (initially_missing_outputs includes it)
- **Dictionary Dependency**: `load_dictionary` must precede `map_lines` for accurate mapping (from dependency-r09-r10)
- **Single-Use Constraints**: Reapplying `map_lines` after success voids the candidate (from dependency-r09-r17)
- **Expansion Order**: Period/store expansions are already present in starting_stock, so focus on account expansion

## Execution Checklist
1. **Confirm Missing Expansions**: Verify `account_expanded` is missing from available_outputs
2. **Expand Account Group**: Apply `expand_account` to produce `account_expanded` (cost: 1 call)
3. **Load Dictionary**: Use `load_dictionary` to attach account dictionary (cost: 1 call)
4. **Validate Prerequisites**: Check `account_expanded` and `dictionary_attached` are in available_outputs
5. **Map Postings**: Execute `map_lines` to assign reporting lines (cost: 1 call, 1 work unit)
6. **Verify Output**: Confirm `mapped_rows` appears in available_outputs
7. **Publish Deliverable**: Use `publish` to submit `mapped_rows` (cost: 1 call)

## Cautions
- Missing `account_expanded` or `dictionary_attached` will invalidate mapping
- Limited work_units (4 total) require careful step prioritization
- `map_lines` is single-use - reapplication voids the candidate
- Ensure `account_expanded` is created before mapping (period/store expansions are already available)

Current observations and environment feedback always override this skill.