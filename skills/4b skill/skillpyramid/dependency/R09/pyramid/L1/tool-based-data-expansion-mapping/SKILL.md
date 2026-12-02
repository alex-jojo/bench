---
name: tool-based-data-expansion-mapping
description: |
  High-level guidance for structured data expansion and mapping workflows in work orders
---

# Tool-Based Data Expansion and Mapping Workflow

## Purpose
Provide a standardized framework for applying tool-based operations in sequence to materialize required outputs for publication.

## When to Use
When tasks involve expanding data groups (store, period, account), attaching dictionaries, mapping lines, and aggregating data to meet deliverable requirements.

## Inputs / Expected Context
- Available outputs from previous steps (base_worksheet, expanded groups, dictionary attachments)
- Required deliverable output (store_expanded, period_expanded, account_expanded, mapped_rows, store_totals)
- Work unit constraints and tool availability

## Workflow
1. **Expand relevant data groups** (store, period, account) using expand_store/expand_period/expand_account
2. **Attach account dictionary** via load_dictionary when required
3. **Map lines** to source postings using map_lines (when reporting-line detail is needed)
4. **Aggregate data** using aggregate to generate store_totals (when needed)
5. **Publish** worksheet when required output is materialized and prerequisites are met

## Verification
- Confirm required output is present in available_outputs
- Validate publication status (accepted/rejected) matches deliverable requirements
- Ensure no irreversible tool applications were voided

## Constraints / Guardrails
- Tools must be applied in order of dependency
- Single-use processing prevents redundant operations
- Required outputs must be explicitly generated
- Publication is conditional on meeting deliverable criteria

## Output
Published worksheet containing materialized outputs for the requested deliverable
