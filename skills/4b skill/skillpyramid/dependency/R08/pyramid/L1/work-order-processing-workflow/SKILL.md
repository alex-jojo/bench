---
name: work-order-processing-workflow
description: |
  A high-level abstraction of the hierarchical workflow for processing work orders by sequentially applying atomic tools to materialize required outputs, validate deliverables, and submit final results.
---

# Work Order Processing Workflow

## Purpose
Define the standardized pattern for processing work orders by sequentially applying atomic tools to materialize required outputs, validate deliverables, and submit final results.

## When to Use
When a work order requires transforming raw data into structured outputs through tool-based processing, with explicit dependencies on grouping expansions, dictionary mappings, and final validation for publication.

## Inputs / Expected Context
- A worksheet containing initial data and pre-existing outputs (starting_stock)
- A target deliverable requiring specific outputs (e.g., period_expanded, store_expanded, mapped_rows)
- Available tools: expand_period, expand_account, expand_store, load_dictionary, map_lines, aggregate, publish

## Workflow
1. **Expand Grouping Context**: Apply `expand_period`, `expand_account`, or `expand_store` to materialize required grouping keys (e.g., period_expanded, account_expanded, store_expanded).
2. **Load Dictionary**: Use `load_dictionary` to attach account metadata when mapping or aggregation is required.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings after dictionary attachment and grouping expansion.
4. **Aggregate Data**: Use `aggregate` to generate totals for grouping keys when deliverables require summarized outputs (e.g., store_totals).
5. **Validate Deliverable**: Confirm all required outputs (e.g., mapped_rows, store_expanded) are present in the worksheet.
6. **Publish**: Submit the worksheet for publication once all prerequisites are met and no single-use processing violations occur.

## Verification
- All required outputs (e.g., period_expanded, store_expanded) must be present in the worksheet.
- No tool has been applied more than once (single-use processing rule).
- The `publish` action is only triggered when the worksheet meets the deliverable criteria.

## Constraints / Guardrails
- Prerequisite outputs (e.g., dictionary_attached, source_rows) must be available before mapping or aggregation.
- Single-use processing: Reapplying tools voids the candidate and ends the order.
- Publication is only valid when all required outputs are explicitly generated through the workflow.

## Output
A completed worksheet with all required outputs for the deliverable, validated through sequential tool application and publication.
