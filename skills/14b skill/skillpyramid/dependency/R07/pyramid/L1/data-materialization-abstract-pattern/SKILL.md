---
name: data-materialization-abstract-pattern
description: |
  High-level abstraction of structured data materialization workflow with group expansion dependencies
---

# Data Materialization Abstract Pattern

## Purpose
Abstract representation of the core procedural schema for data materialization tasks involving group expansion prerequisites, data preparation (indexing/mapping), and output finalization (aggregation/publication).

## When to Use
When executing tasks requiring structured data outputs (mapped_rows, store_totals, account_index) through a sequence of group expansions (period, account, store) and dependent processing steps.

## Inputs / Expected Context
- Starting worksheet with potential nested groups (period, account, store)
- Supplier batch containing base data
- Required deliverable output (mapped_rows, store_totals, account_index, etc.)

## Workflow
1. Expand necessary groups (period, account, store) to unlock data dependencies
2. Prepare data through indexing (index_accounts), dictionary attachment (load_dictionary), or mapping (map_lines) as required by deliverable
3. Aggregate data (aggregate) if store-level totals are needed
4. Publish when all required outputs are materialized and prerequisites are satisfied

## Verification
Confirm required outputs (mapped_rows, store_totals, account_index) are present in available_outputs before publication. Ensure all prerequisite steps (expansions, indexing, mapping) have been completed in correct order.

## Constraints / Guardrails
- Group expansions must precede dependent processing steps
- Indexing requires dictionary attachment as prerequisite
- Mapping requires source_rows availability
- Aggregation requires mapped_rows as prerequisite
- Publication only valid when deliverable outputs are fully materialized

## Output
Structured data materialization workflow with all required outputs (mapped_rows, store_totals, account_index) successfully published according to task requirements
