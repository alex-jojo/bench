# Generate Mapped Rows for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by attaching the account dictionary and applying mapping logic to assign reporting lines to source accounts, ensuring compliance with work unit and call limits.

## Possible Strategies
1. Attach the account dictionary via `load_dictionary` to establish linkage
2. Expand period and store groups to unlock mapping prerequisites
3. Apply `map_lines` to assign reporting lines using expanded groups and dictionary linkage
4. Verify output availability before publication

## Retrieved Lessons
- **dependency-r05-r17**: Dictionary attachment is mandatory before mapping
- **dependency-r05-r06**: Mapping requires `dictionary_attached` and expanded groups
- **expand-groups-for-source-rows**: Group expansions must follow dictionary attachment
- **dependency-r05-r01**: Dictionary linkage enables downstream operations
- **dependency-r05-r10**: Period/store expansions are prerequisites for mapping

## Execution Checklist
1. **Check dictionary attachment**: Verify `dictionary_attached` is in `available_outputs` via `inspect`  
   - If missing, call `load_dictionary` (costs 1 call, 1 work unit)
   
2. **Expand period group**: Call `expand_period` to produce `period_expanded`  
   - Requires `dictionary_attached` (already verified)  
   - Costs 1 call, 1 work unit

3. **Expand store group**: Call `expand_store` to produce `store_expanded`  
   - Requires `dictionary_attached` (already verified)  
   - Costs 1 call, 1 work unit

4. **Map source rows**: Call `map_lines` with `period_expanded`, `store_expanded`, and `dictionary_attached`  
   - Produces required `mapped_rows`  
   - Costs 1 call, 1 work unit

5. **Verify output**: Call `inspect` to confirm `mapped_rows` in `available_outputs`  
   - Costs 1 call, 0 work units

6. **Publish deliverable**: Call `publish` when `mapped_rows` is confirmed  
   - Costs 1 call, 0 work units

## Cautions
- **Prerequisite dependency**: Cannot proceed without `dictionary_attached`
- **Work unit limit**: Total of 5 work units allocated (steps 1-4 consume 4 units)
- **Call limit**: 7 remaining calls (steps 1-6 consume 6 calls)
- **Single-use operations**: Cannot reapply `load_dictionary` or `expand_*` after successful execution
- **Order sensitivity**: Expansions must occur before mapping

Current observations and environment feedback always override this skill.