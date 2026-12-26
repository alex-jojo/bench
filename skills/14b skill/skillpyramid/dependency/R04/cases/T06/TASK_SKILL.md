# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation with group expansion for deliverables requiring store-period-reporting-line totals

## Possible Strategies
1. Expand period groups to unlock source data
2. Attach account dictionary for accurate mapping
3. Map source rows to reporting lines
4. Aggregate results by period/store/line

## Retrieved Lessons
- From "group-expansion-sequence-for-data-unlocking": Expand groups in store → account → period order when needed, but prioritize period expansion if source_rows is missing
- From "dependency-r04-r05": Mapping requires dictionary attachment and period expansion to unlock source data

## Execution Checklist
1. **Verify source_rows availability**:
   - If missing, apply `expand_period` to unlock temporal data
   - Confirm `source_rows` appears in available_outputs

2. **Attach account dictionary**:
   - Apply `load_dictionary` if `dictionary_attached` is missing
   - Ensure dictionary is ready for mapping operations

3. **Map reporting lines**:
   - Apply `map_lines` to assign lines to postings
   - Confirm `mapped_rows` appears in available_outputs

4. **Aggregate results**:
   - Apply `aggregate` with grouping keys: period, store, reporting line
   - Confirm `store_totals` appears in available_outputs

5. **Publish when ready**:
   - Only publish if `store_totals` is available and all prerequisites are satisfied
   - Avoid redundant processing that might overwrite required outputs

## Cautions
- Single-use operations void candidates if reused (e.g., `expand_period` or `map_lines`)
- Resource constraints: 6 work units and 8 remaining calls available
- Always verify prerequisites before applying transformations (e.g., `map_lines` requires `source_rows` and `dictionary_attached`)
- Avoid mapping/aggregation if deliverable is `source_rows` (could overwrite required output)

Current observations and environment feedback always override this skill.