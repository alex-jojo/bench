# Account Index Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by linking source account codes to supplier record keys using the base worksheet and required tools.

## Possible Strategies
1. Load the account dictionary to enable indexing.
2. Use `index_accounts` to build the batch index directly.
3. Validate the output via `inspect` before publication.

## Retrieved Lessons
- **Dependency-r07-r04**: Directly use `index_accounts` if the dictionary is pre-attached. Load the dictionary first if it's missing.
- **Dependency-r07-r19**: Ensure prerequisite groups are expanded if needed, but this task avoids unnecessary expansions.
- **Dependency-r07-r02**: Confirm `account_expanded` is not required here due to direct indexing.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for indexing).  
   - *Check*: Confirm `dictionary_attached` appears in available_outputs.  
2. **Build Index**: Apply `index_accounts` to generate `account_index` from the base worksheet.  
   - *Check*: Ensure `account_index` is produced and available.  
3. **Validate Output**: Use `inspect` to verify `account_index` exists and meets deliverable requirements.  
   - *Check*: No missing prerequisites (e.g., `source_rows`, `dictionary_attached`).  
4. **Publish**: Submit the worksheet via `publish` once `account_index` is confirmed.  
   - *Check*: Work units (2) and remaining calls (4) are sufficient for this sequence.

## Cautions
- **Dictionary Dependency**: Fails if `load_dictionary` is skipped (dictionary not attached).  
- **Work Unit Limits**: Uses 2 work units (1 for `load_dictionary`, 1 for `index_accounts`). No excess calls.  
- **Prerequisite Checks**: Ensure `dictionary_attached` is present before `index_accounts` to avoid voiding the candidate.  
- **No Redundant Steps**: Avoid unnecessary expansions (`expand_account`, `expand_store`) as they are not required for direct indexing.  

Current observations and environment feedback always override this skill.