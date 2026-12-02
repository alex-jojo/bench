# Year-End Ledger Closure Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line while preserving year-end adjustment batch entries. This task requires mapping source rows to reporting lines, aggregating totals, and ensuring adjustment entries remain unaltered.

## Possible Strategies
1. Load account dictionary to enable line mapping
2. Map source rows to reporting lines using expanded groups
3. Aggregate mapped rows to produce store totals
4. Verify totals meet requirements before publication

## Retrieved Lessons
- **Mapping requires expansion/dictionary** (dependency-r04-r10): Account and period expansions, dictionary attachment, and optional store expansion are foundational for line mapping.
- **Ordered processing with store expansion** (dependency-r04-r17): Store expansion must precede dictionary loading and mapping to ensure proper grouping.
- **Group expansion outputs** (expand-store): Store expansion produces necessary outputs for aggregation and reporting.

## Execution Checklist
- [ ] Inspect available_outputs to confirm starting_stock contains: base_worksheet, account_expanded, period_expanded, store_expanded, source_rows
- [ ] Execute `load_dictionary` to attach account dictionary (required before mapping)
- [ ] Apply `map_lines` to assign reporting lines to source_rows using expanded accounts, periods, and dictionary
- [ ] Verify `mapped_rows` appears in available_outputs
- [ ] Execute `aggregate` to produce store_totals from mapped rows
- [ ] Inspect available_outputs to confirm store_totals contains signed totals per period/store/reporting line
- [ ] Publish worksheet when store_totals meets deliverable criteria

## Cautions
- Do not reapply expansions to already-open groups (e.g., store_expanded is already in starting_stock)
- Ensure dictionary attachment occurs before line mapping
- Preserve base worksheet integrity for adjustment entries
- Monitor work_units: aggregation costs 1 unit, leaving 3 units for potential rework
- Verify totals include equal signed amounts for adjustment batch entries

Current observations and environment feedback always override this skill.