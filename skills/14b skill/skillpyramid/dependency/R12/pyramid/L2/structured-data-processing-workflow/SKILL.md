---
name: structured-data-processing-workflow
description: |
  High-level abstract workflow for structured data processing with prerequisite validation and modular tool sequencing
---

# Structured Data Processing Workflow with Prerequisite Validation and Modular Tool Sequencing

## Purpose
Define a reusable pattern for data processing tasks that require expanding nested groups, attaching dependencies, mapping data, and aggregating results, while ensuring deliverable-specific output verification and respecting tool dependencies.

## When to Use
Apply when processing worksheets that require structured data transformation, including expanding groups, attaching dictionaries, mapping lines, and aggregating results, with explicit dependencies between operations and deliverables.

## Inputs / Expected Context
- Required deliverable (e.g., `account_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`)
- Starting worksheet with initial outputs (e.g., `base_worksheet`, `account_index`)
- Available tools (`expand_*`, `load_dictionary`, `map_lines`, `aggregate`)

## Workflow
1. **Validate Prerequisites**: Use `inspect` to confirm availability of required outputs and unvoided tools.
2. **Expand Nested Groups**: Apply `expand_account`, `expand_store`, or `expand_period` to unlock nested data structures if required by the deliverable.
3. **Attach Dependencies**: Use `load_dictionary` to attach account dictionaries if needed for mapping or indexing.
4. **Map Data**: Execute `map_lines` to assign reporting lines to postings, producing `mapped_rows` as an intermediate output.
5. **Aggregate Results**: Apply `aggregate` to compute totals if the deliverable requires `store_totals`.
6. **Publish**: Confirm required outputs are present and submit the worksheet.

## Verification
- Ensure all required outputs (e.g., `account_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`) are present in `available_outputs`.
- Confirm no irreversible voids occurred during tool application.
- Validate deliverable matches the work order's target.

## Constraints / Guardrails
- Tools must be applied in logical sequence: expansions first, then mappings, then aggregations.
- Skipping a prerequisite (e.g., `expand_period` before `map_lines`) voids the candidate.
- Redundant operations (e.g., re-expanding already-unlocked groups) waste work units.
- Dictionary attachment (`load_dictionary`) is required before mapping or indexing if not already present in `starting_stock`.

## Output
A worksheet meeting the specified deliverable with all required outputs (`account_expanded`, `mapped_rows`, `store_totals`, or `dictionary_attached`) available for publication, following the structured workflow pattern.
