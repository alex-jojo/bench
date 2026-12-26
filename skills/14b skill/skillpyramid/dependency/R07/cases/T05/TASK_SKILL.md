# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet-processing to deliver original postings with reporting lines assigned to each source account via mapped_rows output

## Possible Strategies
Expand account groups, index accounts, then map lines to achieve reporting line assignment. Prioritize prerequisite fulfillment: dictionary attachment before indexing, account expansion before mapping.

## Retrieved Lessons
- dependency-r07-r10: Account expansion (expand_account) and store expansion (expand_store) must precede mapping operations
- dependency-r07-r06: Dictionary attachment (load_dictionary) and account indexing (index_accounts) are prerequisites for mapping
- dependency-r07-r12: Indexing (index_accounts) requires dictionary attachment (dictionary_attached) to succeed

## Execution Checklist
1. Confirm account_expanded is missing from available_outputs
2. Apply expand_account to generate account_expanded (requires 1 work unit)
3. Verify dictionary_attached is missing from available_outputs
4. Apply load_dictionary to attach account dictionary (requires 1 work unit)
5. Confirm account_index is missing from available_outputs
6. Apply index_accounts to create account_index (requires 1 work unit)
7. Apply map_lines to assign reporting lines to postings (requires 1 work unit)
8. Verify mapped_rows appears in available_outputs
9. Execute publish to submit deliverable (requires 1 work unit)

## Cautions
- Ensure work_units ≥ 5 to complete all processing steps
- Never apply index_accounts without first attaching the dictionary via load_dictionary
- Confirm account_expanded is available before proceeding to indexing
- Avoid duplicate processing operations that would void the candidate
- Verify mapped_rows meets deliverable requirements before publishing

Current observations and environment feedback always override this skill.