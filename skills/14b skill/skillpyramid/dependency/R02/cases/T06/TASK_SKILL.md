# Store Totals Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data aggregation task to deliver store totals grouped by period, store, and reporting line.

## Possible Strategies
1. Load account dictionary to enable mapping
2. Expand account and store groups to expose source data
3. Reuse shared indexing/mapping workflow to generate mapped rows
4. Aggregate results by required grouping keys
5. Finalize with publication when store_totals is complete

## Retrieved Lessons
- dependency-r02-r07: Confirmed that reusing index-accounts-map-lines workflow followed by aggregation produces store_totals with optimal call count (4 calls) when prerequisite outputs are present
- dependency-r02-r05: Validated that expanding account groups first enables source_rows needed for mapping
- dependency-r02-r08: Demonstrated that group expansion sequence (account → store → period) is critical for source data availability

## Execution Checklist
1. [load_dictionary] Attach account dictionary to workbook (if missing)
2. [expand_account] Open account groups to expose source_rows
3. [expand_store] Open store groups to enable store-level grouping
4. [reuse index-accounts-map-lines] Generate account index and map postings to reporting lines
5. [aggregate] Produce store_totals using grouping keys: period, store, reporting line
6. [publish] Submit worksheet when store_totals is available

## Cautions
- Verify dictionary_attached exists before mapping operations
- Avoid redundant expansions if groups are already open
- Monitor work_units to prevent exhaustion during processing
- Ensure period_expanded is available before aggregation
- Do not apply operations that have already been performed by the supplier

Current observations and environment feedback always override this skill.