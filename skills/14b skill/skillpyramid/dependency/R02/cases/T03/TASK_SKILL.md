# Reporting Line Detail Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings in financial worksheets, following a reusable workflow for financial data mapping.

## Possible Strategies
1. Load the account dictionary to enable indexing
2. Expand account groups to expose source rows
3. Reuse the shared index-accounts-map-lines workflow to generate mapped rows
4. Verify output completeness before publication

## Retrieved Lessons
- **dependency-r02-r05**: Account expansion precedes line mapping workflow
- **index-accounts-map-lines**: Core sequence for generating mapped rows (indexing + mapping)
- **dependency-r02-r10**: Reuse of mapping workflows for reporting-line detail
- **dependency-r02-r06**: Dictionary attachment is prerequisite for account indexing

## Execution Checklist
1. Confirm `dictionary_attached` is available:
   - If missing, apply `load_dictionary` (costs 1 work unit)
2. Ensure `source_rows` are available:
   - If missing, apply `expand_account` (costs 1 work unit)
3. Reuse index-accounts-map-lines workflow:
   - Apply `index_accounts` (requires `dictionary_attached` and `source_rows`)
   - Apply `map_lines` (requires `account_index` from previous step)
4. Verify `mapped_rows` appears in `available_outputs`
5. Apply `publish` when deliverable requirements are met

## Cautions
- Avoid redundant expansions: Only expand groups if required outputs are missing
- Verify prerequisites: Ensure `dictionary_attached` and `source_rows` exist before indexing
- Respect single-use constraints: Each processing tool can only be applied once
- Monitor work units: Indexing and mapping consume 2 work units each
- Check for voided candidates: Never apply operations with missing prerequisites

Current observations and environment feedback always override this skill.