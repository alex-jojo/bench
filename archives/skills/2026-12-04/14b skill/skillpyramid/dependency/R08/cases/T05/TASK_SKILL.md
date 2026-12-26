# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping deliverable requiring assignment of reporting lines to source accounts via `map_lines`, with strict prerequisite validation to avoid voiding the candidate.

## Possible Strategies
1. Validate dictionary attachment prerequisite
2. Expand account/store groups if source_rows are missing
3. Apply mapping operation only after prerequisites are confirmed
4. Publish when mapped_rows is available

## Retrieved Lessons
- Group expansions (account, period, store) must be validated before unlocking source_rows or mapped_rows
- Dictionary attachment (load_dictionary) must precede mapping operations
- Avoid aggregation operations when deliverable requires mapped_rows
- Single-use processing constraints require careful tracking of remaining calls/work units

## Execution Checklist
1. [Inspect] Confirm availability of starting_stock (base_worksheet, period_expanded)
2. [Inspect] Check if dictionary_attached is present in available_outputs
3. If dictionary_attached is missing:
   - [Load dictionary] Apply load_dictionary to produce dictionary_attached
4. [Inspect] Verify source_rows are available (may require expand_account/expand_store if missing)
5. [Map lines] Apply map_lines to assign reporting lines to source postings, producing mapped_rows
6. [Publish] Submit worksheet when mapped_rows is available in available_outputs

## Cautions
- Cannot reuse already-performed operations (single-use constraint)
- Must verify dictionary_attachment exists before mapping
- Must avoid operations with missing prerequisites (e.g., map_lines without source_rows)
- Must track remaining work units (5 available) and calls (7 remaining) carefully
- Avoid aggregation operations (produce store_totals) which void the candidate

Current observations and environment feedback always override this skill.