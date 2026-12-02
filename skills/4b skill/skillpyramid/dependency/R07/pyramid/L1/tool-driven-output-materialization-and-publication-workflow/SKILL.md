---
name: tool-driven-output-materialization-and-publication-workflow
description: |
  High-level workflow for materializing required outputs via tool application and ensuring deliverable compliance through structured processing sequences.
---

# Tool-Driven Output Materialization and Publication Workflow

## Purpose
Define a reusable pattern for leveraging tool-based output generation to meet deliverable requirements, ensuring minimal processing and correct publication sequences.

## When to Use
- When a work order requires materializing specific outputs (e.g., period_expanded, store_expanded, account_index) via tool application.
- When publication depends on the presence of explicitly generated outputs, not pre-existing data.

## Inputs / Expected Context
- A worksheet with available outputs (e.g., starting_stock).
- A list of required outputs (e.g., store_expanded, account_index, mapped_rows).
- Tool definitions (e.g., expand_period, index_accounts, map_lines).

## Workflow
1. **Identify Required Outputs**: Determine which outputs (e.g., store_expanded) are needed for the deliverable.
2. **Apply Tools Sequentially**: Use tools (e.g., expand_period, expand_account) to generate required outputs, ensuring dependencies are met.
3. **Verify Output Availability**: Confirm all required outputs (e.g., account_index) are present in available_outputs.
4. **Publish Worksheet**: Submit the worksheet for publication once all required outputs are materialized.

## Verification
- Check that the required output (e.g., store_expanded) is present in available_outputs.
- Confirm publication was accepted (`publication_accepted`) after all prerequisites are satisfied.

## Constraints / Guardrails
- Only apply tools necessary to generate missing outputs (e.g., avoid redundant expansions).
- Do not alter data through unnecessary steps (e.g., avoid map_lines if source_rows are already valid).
- Ensure tool application order respects dependencies (e.g., index_accounts before map_lines).

## Output
A successfully published worksheet containing all required outputs (e.g., store_expanded, account_index) and no irreparable candidate voids.
