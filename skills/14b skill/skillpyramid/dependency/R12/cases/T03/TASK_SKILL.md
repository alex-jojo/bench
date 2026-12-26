# Reporting Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping to deliver original postings with a reporting line assigned to each source account, producing `mapped_rows` as the required output.

## Possible Strategies
1. **Core Workflow**: Follow the sequence `index_accounts` → `load_dictionary` → `map_lines` to generate `mapped_rows` (as validated in dependency-r12-r06).
2. **Prerequisite Validation**: Use `inspect` to confirm availability of `source_rows` before applying `map_lines`. If missing, expand required groups (e.g., `expand_account`, `expand_store`, `expand_period`) to generate `source_rows` (as suggested in dependency-r12-r08).
3. **Optimized Execution**: Skip redundant expansions if `account_expanded`, `store_expanded`, or `period_expanded` are already present in `starting_stock` (as per dependency-r12-r07).

## Retrieved Lessons
- **dependency-r12-r06**: Confirms the 3-step sequence `index_accounts` → `load_dictionary` → `map_lines` is necessary to produce `mapped_rows` when `account_index` and `dictionary_attached` are missing.
- **structured-data-processing-workflow**: Emphasizes validating prerequisites (e.g., `source_rows`, `account_index`) and applying tools in logical sequence (expansions → dependencies → mapping).
- **dependency-r12-r08**: Demonstrates that expanding `account`, `store`, and `period` groups is critical to unlock `source_rows` when they are initially missing.

## Execution Checklist
1. **Validate Prerequisites**: 
   - Use `inspect` to confirm `source_rows` are present in `available_outputs`. If missing, proceed to Step 2.
   - Confirm `account_index` and `dictionary_attached` are not already present (as per initial_observation).

2. **Generate Required Outputs**:
   - Apply `index_accounts` to create `account_index` (if missing).
   - Apply `load_dictionary` to attach the account dictionary (producing `dictionary_attached`).
   - If `source_rows` are still missing, apply `expand_account`, `expand_store`, and `expand_period` to unlock them.

3. **Map Lines**:
   - Apply `map_lines` to assign reporting lines to postings, generating `mapped_rows`.

4. **Publish**:
   - Confirm `mapped_rows` is present in `available_outputs` and matches the deliverable target.
   - Execute `publish` to submit the worksheet.

## Cautions
- **Avoid Redundant Expansions**: If `account_expanded`, `store_expanded`, or `period_expanded` are already in `starting_stock`, skip corresponding `expand_*` steps to save work units.
- **Ensure Source Rows Accessibility**: If `source_rows` are missing, failing to expand groups will prevent `map_lines` from executing, leading to publication failure.
- **Verify Dictionary Attachment**: `load_dictionary` must precede `map_lines` to ensure the account dictionary is available for mapping.
- **Resource Constraints**: With only 6 work units and 8 remaining calls, prioritize steps that directly contribute to `mapped_rows` (e.g., `index_accounts`, `load_dictionary`, `map_lines`) over exploratory expansions.

Current observations and environment feedback always override this skill.