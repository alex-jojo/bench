---
name: hierarchical-data-materialization-workflow
description: |
  A unified workflow for transforming hierarchical data into structured outputs through sequential group expansion, dictionary integration, indexing, mapping, and aggregation.
---

# Hierarchical Data Materialization Workflow

## Purpose
Provide a reusable, task-specific framework for systematically processing nested worksheet data into structured outputs (e.g., `store_totals`, `mapped_rows`) by composing group expansion, dictionary attachment, indexing, mapping, and aggregation operations in an optimal sequence.

## When to Use
When processing hierarchical datasets requiring nested group access, supplier key alignment, or aggregated reporting by periods, accounts, or stores. Applicable to tasks where deliverables depend on sequential data unlocking and transformation.

## Inputs / Expected Context
- Starting worksheet with supplier batch data
- Defined deliverable target (e.g., `store_totals`, `mapped_rows`)
- Available tools: `expand_period`, `expand_account`, `expand_store`, `load_dictionary`, `index_accounts`, `map_lines`, `aggregate`

## Workflow
1. **Group Expansion**: Unlock nested data by expanding period, account, or store groups (e.g., `expand_store` for `source_rows`) as needed for the deliverable.
2. **Dictionary Integration**: Attach account dictionary using `load_dictionary` if required for indexing/mapping operations.
3. **Account Indexing**: Link source accounts to supplier records using `index_accounts` (requires `dictionary_attached`).
4. **Data Mapping**: Assign reporting lines to postings via `map_lines` (requires `source_rows` and `account_index`).
5. **Aggregation**: Summarize mapped data into grouped totals (e.g., `store_totals`) using `aggregate` (requires `mapped_rows`).
6. **Publication**: Submit worksheet once all required outputs are materialized and validated.

## Verification
- Confirm required outputs (e.g., `mapped_rows`, `store_totals`) are present in `available_outputs`.
- Ensure no voided operations or missing prerequisites:
  - `map_lines` requires `source_rows` and `account_index`
  - `aggregate` requires `mapped_rows`
  - `index_accounts` requires `dictionary_attached`

## Constraints / Guardrails
- **Single-use operations**: Reusing a tool after application or publication voids the candidate.
- **Prerequisite dependencies**: 
  - `map_lines` requires `source_rows` and `account_index`
  - `aggregate` requires `mapped_rows`
  - `index_accounts` requires `dictionary_attached`

## Output
A worksheet with all required deliverables materialized (e.g., `period_expanded`, `account_index`, `mapped_rows`, `store_totals`) ready for publication, following the optimal sequence of operations for the specific task.
