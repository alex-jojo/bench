# Source Posting Registration Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-unlocking: Deliver source_rows with period, store, source account, and signed amount fields populated

## Possible Strategies
1. Expand required account/period groups to unlock source_rows through sequential expansion
2. Avoid mapping operations that would overwrite source_rows
3. Leverage existing store_expanded in starting_stock to minimize redundant steps

## Retrieved Lessons
- **dependency-r04-r08**: Expanding all three groups (store → account → period) is necessary to reveal source_rows, but store is already expanded in starting_stock
- **group-expansion-sequence-for-data-unlocking**: Sequential expansion enables data access but should avoid redundant store expansion
- **dependency-r04-r20**: Mapping operations may overwrite source_rows and should be avoided when deliverable is source_rows

## Execution Checklist
1. [Inspect] Confirm store_expanded is present in starting_stock (already available)
2. [Expand] Apply `expand_account` to unlock account details (if not already expanded)
3. [Expand] Apply `expand_period` to access temporal data (if not already expanded)
4. [Verify] Check available_outputs for source_rows after expansions
5. [Publish] Submit worksheet when source_rows meets deliverable requirements

## Cautions
- Avoid redundant `expand_store` as it's already in starting_stock
- Work units are limited - prioritize essential operations (only 2 available)
- Aggregation (`aggregate`) and mapping (`map_lines`) may overwrite source_rows and should be skipped for this deliverable
- If source_rows is not available after expansions, consider if additional prerequisites (like dictionary attachment) are needed

Current observations and environment feedback always override this skill.