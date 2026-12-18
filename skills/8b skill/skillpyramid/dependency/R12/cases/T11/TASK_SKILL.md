# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows containing one original posting per row with period, store, source account, and signed amount by expanding required groups and mapping data after dictionary attachment.

## Possible Strategies
1. Load dictionary to enable group expansion and mapping
2. Expand period and store groups (account is already expanded in starting_stock)
3. Map source data to produce source_rows
4. Verify output completeness before publication

## Retrieved Lessons
- **dependency-r12-r08**: Expand account/store/period groups after dictionary attachment to produce source_rows
- **dependency-r12-r10**: Require dictionary attachment before mapping operations
- **dependency-r12-r18**: Period expansion must precede publication with dictionary loaded

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`) - Required prerequisite for all group expansions and mapping
2. **Expand Period** (`expand_period`) - Open period group for mapping
3. **Expand Store** (`expand_store`) - Open store group for mapping
4. **Inspect Outputs** (`inspect`) - Confirm `source_rows` appears in `available_outputs`
5. **Publish** (`publish`) - Submit worksheet when `source_rows` is confirmed

## Cautions
- Missing dictionary attachment voids all subsequent operations
- Overlapping group expansions require sequential execution
- Work unit limits (2 units) require optimal operation ordering
- Publication fails if `source_rows` is not fully expanded

Current observations and environment feedback always override this skill.