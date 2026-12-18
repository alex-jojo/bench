# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount fields by expanding necessary groups and mapping data within resource constraints.

## Possible Strategies
1. Load account dictionary to enable account mapping
2. Expand period, account, and store groups sequentially
3. Verify source_rows availability through group expansion
4. Publish directly if source_rows is available
5. Fallback to mapping if expansion fails

## Retrieved Lessons
- **Group Expansion Prerequisites**: Requires `dictionary_attached` for account mapping (from dependency-r08-r11)
- **Direct Publication**: Can publish `source_rows` after group expansion without mapping (from dependency-r08-r20)
- **Expansion Order**: Expand outermost groups first (from expand-group-to-materialize-key)
- **Resource Management**: Must complete within 3 work units and 5 calls (from task_instruction)

## Execution Checklist
1. **Load Dictionary**: `load_dictionary` (produces `dictionary_attached`) - 1 call, 1 work unit
2. **Expand Period**: `expand_period` (produces `period_expanded`) - 1 call, 1 work unit
3. **Expand Account**: `expand_account` (produces `account_expanded`) - 1 call, 1 work unit
4. **Expand Store**: `expand_store` (produces `store_expanded`) - 1 call, 1 work unit
5. **Check Availability**: Use `inspect` to verify `source_rows` in `available_outputs` - 1 call, 0 work units
6. **Publish**: `publish` if `source_rows` is available - 1 call, 0 work units

## Cautions
- **Prerequisite Check**: Ensure `dictionary_attached` is available before expansion
- **Single-use Constraints**: Reusing expansions voids the candidate
- **Resource Limits**: Total calls ≤ 5, work units ≤ 3
- **Fallback Strategy**: If `source_rows` not available, proceed with `map_lines` (1 call, 1 work unit) before publishing
- **Irreversible Failures**: Failed expansions permanently void the candidate

Current observations and environment feedback always override this skill.