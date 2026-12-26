# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured approach to materialize store totals per period and store by expanding grouping hierarchies, mapping reporting lines, and applying aggregation.

## Possible Strategies
1. Expand period and store groups to expose required hierarchies.
2. Attach account dictionary for line mapping.
3. Map reporting lines to source accounts.
4. Aggregate totals using expanded groups and mapped lines.
5. Publish final totals when ready.

## Retrieved Lessons
- **Sequence expansion**: Expand `expand_period` and `expand_store` to generate required grouping keys.
- **Dictionary attachment**: Use `load_dictionary` before `map_lines` to enable reporting line mapping.
- **Aggregation**: Apply `aggregate` after mapping to generate `store_totals`.
- **Publication**: Execute `publish` once all deliverables are materialized.

## Execution Checklist
1. **Check for missing groups**: If `period_expanded` or `store_expanded` are missing, apply `expand_period` or `expand_store`.
2. **Attach dictionary**: If `dictionary_attached` is missing, execute `load_dictionary`.
3. **Map lines**: Use `map_lines` after dictionary attachment to generate `mapped_rows`.
4. **Aggregate totals**: Apply `aggregate` with `mapped_rows` and expanded groups to produce `store_totals`.
5. **Publish results**: Submit worksheet via `publish` when `store_totals` is validated.

## Cautions
- **Resource constraints**: Use `release_candidates` and `work_units` efficiently; avoid redundant tool applications.
- **Prerequisite checks**: Missing `period_expanded`, `store_expanded`, or `dictionary_attached` voids the candidate.
- **Single-use rules**: Reapplying already performed tools invalidates the candidate.
- **Order dependency**: `load_dictionary` must precede `map_lines`; `aggregate` requires `mapped_rows` and expanded groups.

Current observations and environment feedback always override this skill.