# Store Total Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver store totals (`store_totals`) grouped by period, store, and reporting line through expansion, mapping, and aggregation.

## Possible Strategies
1. Expand required groups (store, period, account) to expose data.
2. Load dictionary to enable reporting line mapping.
3. Map original postings to reporting lines.
4. Aggregate mapped data into store totals.
5. Publish when deliverable requirements are satisfied.

## Retrieved Lessons
- **expand-group-for-output-materialization**: Direct group expansion for required outputs (e.g., `expand_period` for period data).
- **dependency-r04-r20**: Sequence of group expansion, mapping, and aggregation for postings with period/store details.
- **dependency-r04-r10**: Dictionary loading enables reporting line mapping after group expansion.
- **dependency-r04-r06**: Indexing and mapping sequence for reporting-line assignment.

## Execution Checklist
1. **Check for missing group expansions**:
   - If `account_expanded` is missing, apply `expand_account`.
   - If `period_expanded` is missing, apply `expand_period`.
   - If `store_expanded` is missing, apply `expand_store`.
2. **Load dictionary**:
   - Apply `load_dictionary` to attach account dictionary (prerequisite for mapping).
3. **Map postings to reporting lines**:
   - Apply `map_lines` to generate `mapped_rows` (requires `period_expanded` and `dictionary_attached`).
4. **Aggregate mapped data**:
   - Apply `aggregate` on `mapped_rows` to produce `store_totals` (groups by period, store, and reporting line).
5. **Publish deliverable**:
   - Confirm `store_totals` is present in `available_outputs` and no unmet dependencies exist.
   - Apply `publish` to submit the worksheet.

## Cautions
- Avoid reusing outputs already voided by prior operations.
- Ensure work units are sufficient for all required processing steps (7 available).
- Verify all group expansions complete before mapping begins.
- Confirm dictionary is attached before mapping (`dictionary_attached` must be present).
- If `mapped_rows` is missing, ensure `load_dictionary` and `expand_period` have been completed.

Current observations and environment feedback always override this skill.