# Source Posting Register Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a worksheet with original postings containing period, store, source account, and signed amount details by expanding groups, mapping lines, and verifying deliverable completeness.

## Possible Strategies
1. Expand account/period/store groups to materialize required keys
2. Load account dictionary to enable valid mapping
3. Map postings to reporting lines
4. Verify source_rows completeness
5. Publish deliverable when requirements are met

## Retrieved Lessons
- From expand-group-for-output-materialization: Direct group expansion is required for output materialization when deliverable explicitly targets group keys
- From dependency-r04-r20: Group expansion + mapping workflow is needed for posting details
- From dependency-r04-r10: Dictionary load is prerequisite for valid mapping operations

## Execution Checklist
1. [Check] Confirm base_worksheet is present in starting_stock
2. [Expand] Apply expand_period to unlock source_rows (required for deliverable)
3. [Expand] Apply expand_account and expand_store to materialize account/period/store group keys
4. [Load] Execute load_dictionary to attach reference data for mapping
5. [Map] Apply map_lines to assign reporting lines, generating mapped_rows
6. [Verify] Confirm presence of source_rows, account_expanded, period_expanded, and store_expanded in available_outputs
7. [Publish] Submit worksheet when all deliverable requirements are satisfied

## Cautions
- Avoid redundant expansions (each tool is single-use and consumes work units)
- Monitor work_units (max 3 available) - prioritize essential expansions
- Ensure expand_period precedes map_lines (source_rows is prerequisite for mapping)
- Verify dictionary is loaded before mapping to avoid invalid outputs
- Publication requires complete source_rows with all required attributes

Current observations and environment feedback always override this skill.