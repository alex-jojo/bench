# Index-Accounts-Map-Lines for Reporting-Line Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to produce mapped_rows with reporting lines assigned to source account postings

## Possible Strategies
1. Ensure dictionary is attached to the workbook
2. Expand account groups to expose source_rows
3. Reuse shared index-accounts-map-lines workflow to produce mapped_rows
4. Verify deliverable meets requirements before publishing

## Retrieved Lessons
- index-accounts-map-lines: Core workflow of account indexing followed by line mapping
- dependency-r02-r18: Account expansion is prerequisite for handoff deliverables requiring account_expanded
- dependency-r02-r05: Expand_account must precede mapping operations to ensure source_rows availability

## Execution Checklist
1. Verify dictionary_attached is present (if missing, apply load_dictionary)
2. Apply expand_account to expose source_rows
3. Reuse index-accounts-map-lines workflow (index_accounts → map_lines)
4. Confirm mapped_rows appears in available_outputs
5. Apply publish when deliverable requirements are satisfied

## Cautions
- Single-use processing voids candidates - verify operations are unexecuted before applying
- Work units are limited (5 available) - prioritize essential steps
- Starting stock contains period_expanded but not account_expanded - must explicitly expand account groups
- Dictionary attachment is required for account indexing - verify before mapping
- Publication succeeds only when mapped_rows meets deliverable format requirements

Current observations and environment feedback always override this skill.