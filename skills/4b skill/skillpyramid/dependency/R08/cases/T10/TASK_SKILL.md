# Store Totals Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a work order to deliver signed totals per period, store, and reporting line by leveraging dictionary mapping, line assignment, and aggregation.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to enable mapping of source rows to reporting lines.
2. **Expand Store Group**: Open the store group to expose `source_rows` required for line mapping.
3. **Map Lines**: Assign reporting lines to original postings using the dictionary and expanded store context.
4. **Aggregate Data**: Generate `store_totals` by grouping data by period and store.
5. **Publish Results**: Submit the finalized worksheet once all prerequisites are met.

## Retrieved Lessons
- **dictionary+mapping+aggregation** (dependency-r08-r07): Load dictionary → map lines → aggregate → publish sequence ensures correct totals with minimal calls.
- **reporting-line workflow** (dependency-r08-r10): Store expansion and dictionary attachment are prerequisites for line mapping.
- **sequential tool application** (work-order-processing-workflow): Follow hierarchical steps to avoid reapplying tools and respect single-use constraints.

## Execution Checklist
- **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (prerequisite for mapping).
- **Expand Store**: Apply `expand_store` to expose `source_rows` (required for line mapping).
- **Map Lines**: Execute `map_lines` to assign reporting lines to source postings.
- **Aggregate**: Run `aggregate` to generate `store_totals` for the target period/store combinations.
- **Publish**: Call `publish` only after `store_totals` is finalized and all required outputs are present.

## Cautions
- **Single-use processing**: Do not reapply `load_dictionary`, `map_lines`, or `aggregate` once executed.
- **Prerequisite checks**: Ensure `dictionary_attached` and `source_rows` are available before mapping.
- **Resource limits**: Monitor work units and release candidates to avoid exceeding constraints.
- **Environment feedback**: Prioritize steps validated by successful trajectories (e.g., R07) and avoid untested alternatives like `expand_account`/`expand_period` unless dataset structure requires them.

Current observations and environment feedback always override this skill.