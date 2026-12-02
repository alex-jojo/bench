# Source Posting Publication Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver source postings with period, store, source account, and signed amount metadata by expanding required groups and publishing.

## Possible Strategies
1. Load the account dictionary to enable mapping and expansion
2. Expand period, store, and account groups in sequence
3. Map original postings to reporting lines using account index
4. Publish the worksheet once all prerequisites are met

## Retrieved Lessons
- **Dictionary Loading**: `load_dictionary` is required before any group expansion (from dependency-r01-r20)
- **Group Expansion Order**: Period → Store → Account sequence enables source_rows publication (from dependency-r01-r08)
- **Atomic Expansion**: Use `expand-group-publish` for consistent group expansion and publication (from expand-group-publish)
- **Prerequisite Validation**: Ensure all group expansions complete before mapping (from dependency-r01-r08)

## Execution Checklist
1. **Load Dictionary**: 
   - Check if `dictionary_attached` is available in `available_outputs`
   - If not, call `load_dictionary` (1 call, 1 work unit)
2. **Expand Period**: 
   - Check if `period_expanded` is available
   - If not, call `expand_period` (1 call, 1 work unit)
3. **Expand Store**: 
   - Check if `store_expanded` is available
   - If not, call `expand_store` (1 call, 1 work unit)
4. **Expand Account**: 
   - Check if `account_expanded` is available
   - If not, call `expand_account` (1 call, 1 work unit)
5. **Map Lines**: 
   - Check if `mapped_rows` is available
   - If not, call `map_lines` (1 call, 1 work unit)
6. **Publish**: 
   - Confirm `source_rows` is available in `available_outputs`
   - Call `publish` (1 call, 0 work units)

## Cautions
- Work units limited to 3: Avoid redundant expansions or unnecessary steps
- Verify `dictionary_attached` is present before expanding groups
- Ensure all group expansions complete before mapping lines
- Do not call `publish` until `source_rows` is available
- If any step fails, inspect worksheet state and retry missing prerequisites
- Maximum 5 calls allowed (initially 5 remaining)