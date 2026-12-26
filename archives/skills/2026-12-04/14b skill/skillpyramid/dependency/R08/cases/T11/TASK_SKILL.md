# Source Posting Register Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a worksheet with source_rows containing original postings, each linked to period, store, source account, and signed amount, by fulfilling prerequisites through dictionary attachment and group expansions.

## Possible Strategies
1. Attach the account dictionary first to satisfy prerequisites for downstream operations
2. Expand account and store groups to unlock source_rows
3. Verify source_rows availability before publication
4. Use minimal calls while respecting work unit constraints

## Retrieved Lessons
- Group expansion sequence requires dictionary attachment first (dependency-r08-r08)
- Dictionary attachment must precede output unlocking (group-expansion-and-prerequisite-validation)
- Store expansion is critical for source_rows availability (dependency-r08-r05)

## Execution Checklist
1. Confirm dictionary is attached via load_dictionary (if missing)
2. Expand account group using expand_account
3. Expand store group using expand_store
4. Verify source_rows appears in available_outputs
5. Publish worksheet when source_rows meets deliverable requirements

## Cautions
- Never expand groups without first attaching the dictionary
- Avoid redundant expansions of already-opened groups
- Monitor work units: 2 available (load_dictionary + expand_account + expand_store would exceed, but starting_stock already includes period_expanded)
- Publication should occur only when source_rows contains all required posting details

Current observations and environment feedback always override this skill.