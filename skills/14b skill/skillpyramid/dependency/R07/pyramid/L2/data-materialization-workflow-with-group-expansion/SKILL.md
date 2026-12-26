---
name: data-materialization-workflow-with-group-expansion
description: |
  High-level pattern for structured data materialization involving group expansion prerequisites
---

# Data Materialization Workflow with Group Expansion and Mapping Prerequisites

## Purpose
Abstract representation of the core sequence required for data materialization tasks: expanding nested groups to unlock data, preparing data through indexing/mapping, and finalizing with aggregation or publication, leveraging the shared procedural schema defined in the abstract pattern.

## When to Use
When executing tasks that require materializing structured data outputs (mapped_rows, store_totals, account_index) through a sequence of group expansions and dependent processing steps, using the reusable abstract pattern for structured data materialization.

## Inputs / Expected Context
- Starting worksheet with potential nested groups (period, account, store)
- Supplier batch containing base data
- Required deliverable output (mapped_rows, store_totals, account_index, etc.)

## Workflow
[reuse skill: data-materialization-abstract-pattern | when: structured data materialization workflow | provides: core procedural schema for group expansion, data preparation, and output finalization]

## Verification
Confirm that required outputs (mapped_rows, store_totals, account_index) are present in available_outputs before publication. Ensure all prerequisite steps (expansions, indexing, mapping) have been completed in correct order.

## Constraints / Guardrails
- Group expansions must be completed before dependent processing steps
- Indexing requires dictionary attachment as prerequisite
- Mapping requires source_rows availability
- Aggregation requires mapped_rows as prerequisite
- Publication only valid when deliverable outputs are fully materialized

## Output
Structured data materialization workflow with all required outputs (mapped_rows, store_totals, account_index) successfully published according to task requirements
