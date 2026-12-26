# Worksheet Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by expanding worksheet groups, mapping lines, and aggregating data per the required deliverable.

## Possible Strategies
1. Expand account/period/store groups to unlock source data
2. Map original postings to reporting lines using existing index and dictionary
3. Aggregate mapped data into period/store/line totals
4. Publish when deliverable is complete

## Retrieved Lessons
- **group-expansion-key-materialization**: Expanding groups is prerequisite for data access when deliverable requires expanded states
- **dependency-r05-r08**: Expanding account/period/store groups generates source_rows needed for mapping
- **dependency-r05-r06**: Mapping requires account_index and dictionary_attached as prerequisites

## Execution Checklist
1. Expand store, period, and account groups (using `expand_store`, `expand_period`, `expand_account`) to generate `source_rows` if missing
2. Verify `mapped_rows` exists. If not, run `map_lines` (requires `account_index` and `dictionary_attached` from starting stock)
3. Verify `store_totals` exists. If not, run `aggregate` (requires `mapped_rows`)
4. Run `publish` when worksheet contains required `store_totals`

## Cautions
- Single-use operations will void the order if applied twice
- Must preserve 5 work units and 7 calls (each processing step consumes 1 work unit)
- Aggregation requires `mapped_rows` as prerequisite
- Publication will fail if deliverable requirements are unmet
- Expanding groups may be unnecessary if `source_rows` are already available in starting stock

Current observations and environment feedback always override this skill.