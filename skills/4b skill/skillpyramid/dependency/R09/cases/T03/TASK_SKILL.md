# Mapping Source Accounts to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts via worksheet expansion, dictionary loading, and mapping tools to generate `mapped_rows`.

## Possible Strategies
1. **Load the account dictionary** to establish mapping schema (`load_dictionary`).  
2. **Expand the account group** to unlock source data (`expand_account`).  
3. **Map lines** to source postings using `map_lines` after ensuring `source_rows` is available.  

## Retrieved Lessons
- **Dictionary loading is required** before mapping (`load_dictionary` → `map_lines`).  
- **Account expansion enables mapping** by making `account_expanded` available.  
- **Prerequisite checks** are critical: `map_lines` fails without `source_rows`.  

## Execution Checklist
1. **Check available outputs**: Confirm `base_worksheet` and `dictionary_attached` are present.  
2. **Load dictionary**: Execute `load_dictionary` to attach the account dictionary.  
3. **Expand account group**: Use `expand_account` to generate `account_expanded`.  
4. **Verify source_rows**: Ensure `source_rows` is in `available_outputs` (may require implicit derivation from `base_worksheet`).  
5. **Map lines**: Run `map_lines` to assign reporting lines, producing `mapped_rows`.  
6. **Publish**: Submit worksheet via `publish` once `mapped_rows` is validated.  

## Cautions
- **Avoid reapplying operations** on already processed data (e.g., reusing `expand_account`).  
- **Ensure `source_rows` is available** before `map_lines`; if missing, derive it from `base_worksheet` via untested workflows.  
- **Single-use processing**: Void candidates if tools are applied after prerequisites are unmet.  
- **Work unit constraints**: Track remaining calls and units to avoid exceeding limits.  

Current observations and environment feedback always override this skill.