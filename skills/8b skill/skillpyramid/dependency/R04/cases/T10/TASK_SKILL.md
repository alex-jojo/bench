# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by expanding groups, mapping reporting lines, and aggregating data to meet the deliverable requirements of one signed total per period, store, and reporting line.

## Possible Strategies
1. Ensure the dictionary is attached to enable group expansion and mapping.
2. Expand the store group to unlock source data for aggregation.
3. Map reporting lines using the dictionary and expanded groups.
4. Aggregate totals by period, store, and reporting line.
5. Publish the final `store_totals` output once all prerequisites are met.

## Retrieved Lessons
- **Dictionary Attachment**: Always verify `dictionary_attached` is present before expanding groups (from `dependency-r04-r12`).
- **Group Expansion**: Use `expand_store` to unlock source data for aggregation (from `expand-group`).
- **Aggregation Workflow**: Apply `aggregate` to produce `store_totals` after mapping (from `dependency-r04-r07`).

## Execution Checklist
1. **Inspect** the worksheet to confirm `dictionary_attached` is in `available_outputs`. If missing, use `load_dictionary` to attach it.  
2. **Expand the store group** using `expand_store` to produce `store_expanded`.  
3. **Map reporting lines** with `map_lines`, leveraging `account_index` and the attached dictionary.  
4. **Aggregate** using `aggregate` to generate `store_totals` grouped by period, store, and reporting line.  
5. **Publish** the worksheet once `store_totals` is in `available_outputs` and all prerequisites are satisfied.  

## Cautions
- **Prerequisite Dependency**: Ensure `dictionary_attached` is present before expanding groups; missing dictionaries void the candidate.  
- **Order Matters**: Expand groups (e.g., `store_expanded`) before mapping and aggregation.  
- **Work Unit Limits**: Monitor remaining work units during aggregation, as it costs 1 unit.  
- **Avoid Redundancy**: Skip steps if outputs like `store_expanded` or `mapped_rows` are already present.  

Current observations and environment feedback always override this skill.