---
name: data-processing-workflow
description: |
  Abstract workflow for data processing with prerequisite validation and tool sequencing
---

# Data Processing Workflow with Prerequisite Validation and Tool Sequencing

## Purpose
Provide a structured approach to data processing tasks by validating prerequisites, applying modular tool sequences, and ensuring deliverables are met through hierarchical operations.

## When to Use
Apply when processing worksheets that require expanding groups, mapping data, aggregating results, or attaching dictionaries, with dependencies between operations and deliverables.

## Inputs / Expected Context
- Required deliverable (e.g., `account_expanded`, `mapped_rows`, `store_totals`)
- Starting worksheet with initial outputs (e.g., `base_worksheet`, `account_index`)
- Available tools (`expand_*`, `load_dictionary`, `map_lines`, `aggregate`)

## Workflow
1. **Validate Prerequisites**: Use `inspect` to confirm availability of required outputs and unvoided tools.
2. **Expand Groups**: Apply `expand_account`, `expand_store`, or `expand_period` to unlock nested data if needed.
3. **Attach Dependencies**: Use `load_dictionary` to attach account dictionaries if required for mapping or indexing.
4. **Map Data**: Execute `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
5. **Aggregate Results**: Apply `aggregate` to compute totals if the deliverable requires `store_totals`.
6. **Publish**: Confirm required outputs are present and submit the worksheet.

## Verification
- Ensure all required outputs (e.g., `account_expanded`, `mapped_rows`, `store_totals`) are present in `available_outputs`.
- Confirm no irreversible voids occurred during tool application.
- Validate deliverable matches the work order's target.

## Constraints / Guardrails
- Tools must be applied in logical sequence: expansions first, then mappings, then aggregations.
- Skipping a prerequisite (e.g., `expand_period` before `map_lines`) voids the candidate.
- Redundant operations (e.g., re-expanding already-unlocked groups) waste work units.

## Output
A worksheet meeting the specified deliverable with all required outputs (`account_expanded`, `mapped_rows`, `store_totals`, or `dictionary_attached`) available for publication.
