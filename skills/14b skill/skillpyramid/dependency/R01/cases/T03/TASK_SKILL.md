# Reporting Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheets requiring `mapped_rows` output by assigning reporting lines to source accounts through structured tool application.

## Possible Strategies
Follow a dependency-aware sequence: expand groups to unlock source data, establish indexing/loading prerequisites, then apply mapping. Prioritize reusing existing outputs to minimize calls.

## Retrieved Lessons
- **dependency-r01-r06**: Confirmed optimal 4-step sequence (index, load, map, publish) when deliverables require `mapped_rows` and starting stock includes necessary expansions.
- **hierarchical-worksheet-preparation**: Emphasizes sequential tool application respecting dependencies (expansions → indexing → mapping).
- **dependency-r01-r10**: Highlights that `expand_store` and `expand_account` may be needed to unlock source data if not present in starting stock.
- **dependency-r01-r08**: Demonstrates that expanding groups (account/period/store) is required to make `source_rows` accessible when missing from starting stock.

## Execution Checklist
1. **Check for source_rows availability** via `inspect` if uncertain. If missing:
   - Apply `expand_account` to unlock nested account data and expose `source_rows`
2. **Index accounts** using `index_accounts` to link source accounts to supplier records
3. **Load dictionary** with `load_dictionary` to attach account dictionary to workbook
4. **Map lines** using `map_lines` to assign reporting lines, producing required `mapped_rows`
5. **Publish** worksheet once `mapped_rows` is available in `available_outputs`

## Cautions
- Avoid redundant expansions (e.g., `expand_period`/`expand_store` if `source_rows` is already accessible)
- Ensure `index_accounts` and `load_dictionary` complete before `map_lines` to avoid voiding the candidate
- Monitor work unit consumption (6 available) to ensure all steps complete
- Do not apply `aggregate` unless `store_totals` is explicitly required (not needed here)
- Publication will fail if `mapped_rows` is not explicitly produced

Current observations and environment feedback always override this skill.