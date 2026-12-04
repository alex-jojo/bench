# Worksheet Aggregation Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding worksheet groups, building account indexes, mapping lines to reporting categories, and aggregating with minimal processing calls.

## Possible Strategies
1. Load dictionary to enable account indexing
2. Build account index for mapping reference
3. Expand period to unlock source rows
4. Map lines to reporting categories
5. Aggregate by period/store/line combination
6. Publish when store_totals is complete

## Retrieved Lessons
- **dependency-r11-r07**: Index-Accounts-Then-Map-Then-Aggregate for Store Totals (with reuse) - Confirms sequence: index → map → aggregate
- **dependency-r11-r17**: Mapping Precedence for Reporting-Line Assignment with Reused Indexing - Emphasizes map_lines must precede aggregation
- **dependency-r11-r05**: Reuse Index, Expand Period, Map Lines, Publish - Demonstrates period expansion as prerequisite for source_rows

## Execution Checklist
1. Confirm `dictionary_attached` is present (load if missing)
2. Apply `index_accounts` to generate `account_index`
3. Apply `expand_period` to unlock `source_rows`
4. Apply `map_lines` to generate `mapped_rows`
5. Apply `aggregate` to produce `store_totals`
6. Call `publish` when `store_totals` is available

## Cautions
- Single-use operations void candidates if reused
- Must sequence index → map → aggregate for valid totals
- Work units limit requires efficient call ordering
- Period expansion is required to access source_rows
- Verify `dictionary_attached` is available before indexing

Current observations and environment feedback always override this skill.