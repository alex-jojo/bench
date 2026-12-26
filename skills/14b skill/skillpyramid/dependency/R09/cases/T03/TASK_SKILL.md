# Reporting Line Mapping Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-processing to deliver mapped_rows by assigning reporting lines to original postings.

## Possible Strategies
1. Expand account group to unlock source_rows
2. Index accounts to create account_index if missing
3. Load dictionary to attach account definitions
4. Map lines to produce required mapped_rows
5. Publish when deliverable is satisfied

## Retrieved Lessons
- From dependency-r09-r08: Expanding account group is necessary to unlock source_rows when they are not in starting_stock
- From dependency-r09-r15: map_lines requires source_rows which are only available after expand_account
- From group-expansion-for-key-materialization: Use expand_* tools to materialize required group keys as prerequisites

## Execution Checklist
1. Check if source_rows is available (inspect if needed)
2. If missing, execute expand_account to generate account_expanded and unlock source_rows
3. If account_index is missing, execute index_accounts
4. If dictionary_attached is missing, execute load_dictionary
5. Execute map_lines to produce mapped_rows
6. Confirm mapped_rows is available in available_outputs
7. Execute publish to complete the order

## Cautions
- Never attempt map_lines without first expanding account group to ensure source_rows availability
- Verify work units are sufficient before executing mapping operations (requires 5 work units for this sequence)
- Avoid redundant calls to operations already performed by the supplier
- Ensure all prerequisites (account_index, dictionary_attached, source_rows) are available before mapping
- Publication requires mapped_rows to be present in available_outputs

Current observations and environment feedback always override this skill.