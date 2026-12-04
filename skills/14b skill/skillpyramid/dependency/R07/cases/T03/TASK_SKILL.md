# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data mapping to deliver `mapped_rows` with reporting lines assigned to original postings

## Possible Strategies
Follow the sequential workflow: 
1. Load account dictionary (if missing)
2. Index source accounts to supplier records
3. Expand store groups to expose source_rows
4. Map source postings to reporting lines
5. Publish when deliverable is complete

## Retrieved Lessons
- From dependency-r07-r05: `index_accounts` must precede `map_lines` and `expand_store` is required to expose `source_rows`
- From dependency-r07-r06: `load_dictionary` is required before `index_accounts` if dictionary is not preloaded
- From hierarchical-data-materialization-workflow: Sequential processing of group expansion, dictionary integration, and mapping operations

## Execution Checklist
1. [Check] Verify if `dictionary_attached` exists in available_outputs
   - If missing, execute `load_dictionary` (costs 1 call, 1 work unit)
2. [Check] Verify if `account_index` exists
   - If missing, execute `index_accounts` (requires `dictionary_attached`, costs 1 call, 1 work unit)
3. [Check] Verify if `source_rows` exists
   - If missing, execute `expand_store` (costs 1 call, 1 work unit)
4. [Execute] Apply `map_lines` to assign reporting lines (requires `source_rows` and `account_index`, produces `mapped_rows`, costs 1 call, 1 work unit)
5. [Verify] Confirm `mapped_rows` appears in available_outputs
6. [Execute] Call `publish` to submit deliverable (costs 1 call, 0 work units)

## Cautions
- Single-use operations: Reusing any processing tool after application will void the candidate
- Resource constraints: Ensure at least 4 work units are available for full processing sequence
- Prerequisite validation: Always confirm `dictionary_attached` is present before using `index_accounts`
- Publication trigger: Only call `publish` when `mapped_rows` is explicitly listed in available_outputs

Current observations and environment feedback always override this skill.