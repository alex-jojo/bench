# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-indexing task to produce `account_index` linking source accounts to supplier record keys using the base worksheet.

## Possible Strategies
1. Load account dictionary first (prerequisite for indexing)
2. Directly apply index_accounts if source data is accessible
3. Avoid unnecessary group expansions if data is already available

## Retrieved Lessons
- **dependency-r07-r12**: Account index requires dictionary attachment before indexing
- **dependency-r07-r04**: Direct indexing is possible from base worksheet if dictionary is preloaded
- **data-materialization-abstract-pattern**: Group expansions may be needed for nested data access

## Execution Checklist
1. Verify `dictionary_attached` is present in available_outputs
   - If missing, execute `load_dictionary` first
2. Execute `index_accounts` to generate `account_index`
   - This requires 1 work unit and 1 call
3. Confirm `account_index` appears in available_outputs
4. Execute `publish` when deliverable is complete

## Cautions
- Work units (2 available) must cover both dictionary loading and indexing steps
- Avoid redundant expansions if source data is already accessible
- Do not overwrite existing `account_index` if already present
- Publication requires 1 call and 0 work units

Current observations and environment feedback always override this skill.