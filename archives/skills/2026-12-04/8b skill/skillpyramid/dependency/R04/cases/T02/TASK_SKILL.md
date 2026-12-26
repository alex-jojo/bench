# Attach Account Dictionary for Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable when the target output is `dictionary_attached` and no additional processing steps are required.

## Possible Strategies
1. Confirm `dictionary_attached` is missing from `available_outputs` using `inspect`.
2. Execute `load_dictionary` to attach the dictionary.
3. Verify `dictionary_attached` is now available via `inspect`.
4. Publish the worksheet once the dictionary is attached.

## Retrieved Lessons
- **dependency-r04-r04**: Prioritizes `load_dictionary` directly for `dictionary_attached` without unnecessary expansions. Assumes `base_worksheet` is already in `starting_stock`.
- **dependency-r04-r05**: Reinforces that `load_dictionary` is sufficient for dictionary attachment, even with store expansion, but store expansion is optional here.
- **dependency-r04-r06**: Confirms `load_dictionary` is the sole required step when `account_expanded` and `period_expanded` are not needed.

## Execution Checklist
- **Check**: `dictionary_attached` is missing from `available_outputs` (use `inspect`).  
- **Action**: `load_dictionary` (costs 1 call, 1 work unit).  
- **Check**: `dictionary_attached` is now in `available_outputs` (use `inspect`).  
- **Action**: `publish` (costs 0 calls, 0 work units).  

## Cautions
- Assumes no additional processing (e.g., store, account, or period expansion) is required.  
- Verify `dictionary_attached` is explicitly needed and no other outputs (e.g., `mapped_rows`, `store_totals`) are required.  
- If `load_dictionary` fails or `dictionary_attached` is already present, the workflow must abort to avoid voiding the candidate.  

Current observations and environment feedback always override this skill.