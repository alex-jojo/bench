# Generate Store Totals with Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce store_totals by expanding account/period/store groups, mapping lines with dictionary linkage, and aggregating data for publication.

## Possible Strategies
1. Confirm dictionary_attached is available from starting_stock
2. Expand account, period, and store groups to unlock source data
3. Map lines using expanded groups and dictionary linkage
4. Aggregate mapped data into store_totals
5. Publish final deliverable

## Retrieved Lessons
- Expand groups (account/period/store) before mapping (from expand-groups-for-source-rows)
- Use dictionary_attached for mapping logic (from dependency-r05-r17)
- Sequential processing: map_lines → aggregate → publish (from dependency-r05-r07)

## Execution Checklist
1. Inspect available_outputs to confirm dictionary_attached is present
2. Expand account group (produces account_expanded)
3. Expand period group (produces period_expanded)
4. Expand store group (produces store_expanded)
5. Map lines using expanded groups (produces mapped_rows)
6. Aggregate mapped_rows into store_totals (produces store_totals)
7. Publish store_totals when available

## Cautions
- Must complete all group expansions before mapping
- Verify mapped_rows exists before aggregation
- Monitor work_units (5 total allowed)
- Ensure store_totals structure matches delivery requirements
- Failure at any step voids the candidate

Current observations and environment feedback always override this skill.