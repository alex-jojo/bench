# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver original postings with reporting lines assigned to each source account (output: mapped_rows).

## Possible Strategies
1. Load account dictionary to enable accurate mapping
2. Expand period group if source_rows are missing
3. Apply map_lines to assign reporting lines to postings
4. Publish when mapped_rows is available

## Retrieved Lessons
- From group-expansion-sequence-for-data-unlocking: Prerequisite expansions (store → account → period) may be needed to unlock data, but avoid redundant expansions if already in starting_stock
- From dependency-r04-r05: map_lines requires dictionary_attachment and period_expanded if source_rows are missing
- From dependency-r04-r06: Dictionary attachment and mapping operations are critical for reporting-line detail
- From dependency-r04-r10: Mapping requires preceding expansions and dictionary attachment

## Execution Checklist
1. [Check] Confirm source_rows availability via inspect (if missing, expand_period first)
2. [Check] Ensure dictionary_attached is present (load_dictionary if missing)
3. [Action] Apply map_lines to assign reporting lines to postings
4. [Check] Verify mapped_rows appears in available_outputs
5. [Action] Publish when deliverable requirements are met

## Cautions
- Dictionary_attachment must precede mapping operations
- Avoid redundant expansions if store_expanded/account_expanded are already in starting_stock
- Verify work_units sufficient for all steps (4 units available)
- Publication requires mapped_rows in available_outputs
- Expanding period may be necessary if source_rows is missing

Current observations and environment feedback always override this skill.