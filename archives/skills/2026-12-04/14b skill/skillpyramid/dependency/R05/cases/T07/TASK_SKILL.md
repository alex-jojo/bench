# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver original postings with reporting lines assigned as `mapped_rows`

## Possible Strategies
1. Validate prerequisites: Confirm `source_rows` availability via `expand_store` and dictionary attachment via `load_dictionary`
2. Execute `map_lines` to assign reporting lines to postings
3. Verify output matches required `mapped_rows` format
4. Finalize with `publish` when deliverable is complete

## Retrieved Lessons
- **dependency-r05-r10** confirms `load_dictionary` → `expand_store` → `map_lines` sequence produces `mapped_rows` with minimal calls
- **expansion-tool-selection-and-application-for-output-materialization** validates that `expand_store` is required to unlock `source_rows` for mapping operations

## Execution Checklist
1. [Inspect] Confirm `source_rows` and `dictionary_attached` are not already present in available_outputs
2. [If missing] Apply `load_dictionary` to attach account dictionary (required for mapping)
3. [If missing] Apply `expand_store` to unlock `source_rows` (prerequisite for mapping)
4. Apply `map_lines` to assign reporting lines to postings
5. [Inspect] Verify `mapped_rows` is present in available_outputs
6. Apply `publish` to submit completed worksheet

## Cautions
- Never apply `map_lines` without first ensuring `source_rows` exists (avoids voiding the candidate)
- Avoid redundant expansions: `account_expanded` is already in starting_stock, so `expand_account` is unnecessary
- Monitor work unit consumption: Mapping operations consume 1 work unit each
- Do not apply `aggregate` unless `store_totals` is explicitly required (not needed here)

Current observations and environment feedback always override this skill.