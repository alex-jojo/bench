# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one original posting per row with period, store, source account, and signed amount by expanding necessary groups and ensuring prerequisite outputs are available.

## Possible Strategies
1. Load the account dictionary to enable accurate mapping
2. Expand the store group to unlock required keys
3. Verify source_rows availability through inspection
4. Publish immediately if deliverable criteria are met

## Retrieved Lessons
- **Group Expansion Dependency**: Account expansion requires `account_index` and `dictionary_attached` (dependency-r08-r11)
- **Direct Publication**: Source rows can appear after store expansion (dependency-r08-r20)
- **Shared Expansion Pattern**: Use the generalized group expansion capability (expand-group-to-materialize-key)

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`) - Attach account dictionary to workbook
2. **Expand Store** (`expand_store`) - Open exposed store group
3. **Inspect** (`inspect`) - Verify `source_rows` appears in `available_outputs`
4. **Publish** (`publish`) - Submit worksheet if deliverable criteria are met

## Cautions
- **Prerequisite Check**: Ensure `dictionary_attached` is available before expansion
- **Single-use Constraint**: Failed expansions permanently void the candidate
- **Work Unit Limit**: Two work units available for processing steps
- **Call Limit**: Four calls allowed for operations

Current observations and environment feedback always override this skill.