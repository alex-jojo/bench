---
name: workflow-driven-worksheet-preparation
description: |
  High-level guidance for composing lower-level skills to prepare a worksheet for publication through sequential tool application and output generation.
---

# Workflow-Driven Worksheet Preparation

## Purpose
Provide a structured pattern for preparing worksheets by applying a sequence of tools to materialize required outputs for successful publication.

## When to Use
When tasks require systematic worksheet preparation involving tool-based output generation for deliverables like store totals, period expansion, or account indexing.

## Inputs / Expected Context
- Required outputs (e.g., store_expanded, account_expanded, period_expanded)
- Starting worksheet state (base_worksheet)
- Available tools (expand_store, expand_account, expand_period, index_accounts, map_lines, aggregate, load_dictionary)

## Workflow
1. **Expand Groups**: Apply expand_store, expand_account, expand_period to materialize key groupings.
2. **Index Data**: Use index_accounts to build batch indexes for account mapping.
3. **Map Lines**: Link source rows to reporting lines via map_lines after dictionary attachment.
4. **Aggregate Data**: Generate totals (store_totals) using aggregated outputs.
5. **Load Dictionary**: Attach account dictionaries (load_dictionary) for mapping and indexing.
6. **Publish**: Submit worksheet when all required outputs (store_expanded, period_expanded, account_index, mapped_rows, store_totals) are present.

## Verification
Confirm worksheet contains all required outputs for publication and that tool applications follow the correct sequence.

## Constraints / Guardrails
- Tools must be applied in the correct order (expand_store → expand_account → expand_period → index_accounts → map_lines → aggregate).
- Single-use processing prevents reapplying tools already performed.
- Missing prerequisites (e.g., dictionary_attached) void the candidate.

## Output
A prepared worksheet with materialized outputs ready for publication, adhering to the required deliverable schema.
