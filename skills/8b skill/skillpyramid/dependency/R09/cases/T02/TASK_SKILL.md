# Attach Dictionary with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet after expanding necessary groups to fulfill the "dictionary_attached" deliverable.

## Possible Strategies
1. Expand the outermost remaining group (store, period, or account) to unlock data for dictionary attachment.
2. Load the account dictionary to produce `dictionary_attached`.
3. Publish the worksheet once the dictionary is successfully attached.

## Retrieved Lessons
- **Group Expansion Prerequisite**: Dictionary attachment requires group expansion (as per `dependency-r09-r04` and `dependency-r09-r19`). 
- **Single-Use Operations**: Expansions and dictionary loading are single-use; reapplying them invalidates the workflow.
- **Validation**: Confirm `dictionary_attached` appears in `available_outputs` after loading.

## Execution Checklist
1. **Inspect** the worksheet to confirm `dictionary_attached` is missing and groups (store, period, account) are unexpanded.  
2. **Expand** the outermost remaining group (e.g., `expand_account`, `expand_period`, or `expand_store`) to unlock data.  
3. **Load the dictionary** using `load_dictionary` to produce `dictionary_attached`.  
4. **Publish** the worksheet via `publish` once `dictionary_attached` is confirmed in `available_outputs`.  

## Cautions
- Group expansion must occur before dictionary loading; skipping this step voids the workflow.  
- Do not reuse expansions or dictionary loading after success; this invalidates the candidate.  
- Ensure sufficient work units (minimum 1 for `load_dictionary`) and calls (minimum 1 for expansion + 1 for loading + 1 for publish).  
Current observations and environment feedback always override this skill.