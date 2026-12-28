---
name: hierarchical-group-expansion-and-processing-for-publication
description: |
  **Abstract Skill:** A procedural schema for hierarchical grouping (period → account → store) and downstream processing steps (dictionary loading, line mapping, aggregation) that is directly implemented by all subordinate skills. These skills represent peer capabilities that follow the same workflow pattern for achieving publication, making this an upward abstract induction of their shared task structure.
---

# Hierarchical Group Expansion and Processing for Publication

## Purpose
Define a reusable workflow for expanding period, account, and store groups in sequence to enable data processing and publication of deliverables like `store_expanded`, `mapped_rows`, or `store_totals`.

## When to Use
- Work orders requiring hierarchical grouping to materialize outputs for publication.
- Tasks where group expansions (period, account, store) are prerequisites for downstream processing.
- Scenarios needing to validate outputs like `period_expanded`, `account_expanded`, or `store_expanded` before final submission.

## Inputs / Expected Context
- Initial worksheet with `base_worksheet` and pre-existing group expansions (e.g., `period_expanded`, `store_expanded`).
- Required deliverables (e.g., `store_totals`, `mapped_rows`, `source_rows`).
- Available tools: `expand_period`, `expand_account`, `expand_store`, `load_dictionary`, `map_lines`, `aggregate`, `publish`.

## Workflow
1. **Expand Groups Sequentially**: Apply `expand_period`, then `expand_account`, then `expand_store` to materialize `period_expanded`, `account_expanded`, and `store_expanded`.
2. **Process Data**: Use `load_dictionary` to attach account dictionaries, `map_lines` to assign reporting lines, or `aggregate` to generate totals based on expanded groups.
3. **Validate Outputs**: Ensure required deliverables (e.g., `store_totals`, `mapped_rows`) are generated and meet criteria.
4. **Publish**: Submit the worksheet for publication once all prerequisites are satisfied.

## Verification
- Confirm `period_expanded`, `account_expanded`, and `store_expanded` are present.
- Validate deliverables (e.g., `store_totals`, `mapped_rows`) are generated and meet the task’s requirements.
- Ensure `publish` succeeds after all required outputs are materialized.

## Constraints / Guardrails
- Group expansions must be applied in the correct order (period → account → store) to avoid candidate voiding.
- Reuse `load_dictionary` and `map_lines` only if prerequisites (e.g., `dictionary_attached`, `source_rows`) are met.
- Single-use processing: Reapplying tools like `expand_account` or `index_accounts` voids the candidate.
- Publication requires all deliverables to be explicitly validated before submission.

## Output
Successful publication of the worksheet after sequential group expansions and downstream processing steps, ensuring deliverables meet the required criteria.
