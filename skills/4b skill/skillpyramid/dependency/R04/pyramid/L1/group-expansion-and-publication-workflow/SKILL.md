---
name: group-expansion-and-publication-workflow
description: |
  A high-level framework for orchestrating group expansions, data processing, and validation steps to achieve structured outputs before publication.
---

# Group Expansion and Publication Workflow

## Purpose
Define a standardized process for expanding accounting groups (store, account, period) and validating outputs before final delivery.

## When to Use
For work orders requiring materialization of group-level keys (store_expanded, account_expanded, period_expanded) and validation of derived outputs (mapped_rows, store_totals) before publication.

## Inputs / Expected Context
- Exposed group structures (store, account, period) for expansion
- Required output definitions (store_totals, mapped_rows, dictionary_attached)
- Work unit availability for processing steps

## Workflow
1. **Group Expansion**: Apply `expand_store`, `expand_account`, or `expand_period` to materialize grouping keys
2. **Data Processing**: Use `map_lines`, `aggregate`, or `load_dictionary` to generate required outputs
3. **Validation**: Confirm presence of deliverable outputs (store_totals, mapped_rows, dictionary_attached)
4. **Publication**: Execute `publish` when worksheet meets deliverable criteria

## Verification
- Check availability of required output (store_totals, mapped_rows, dictionary_attached)
- Confirm no irreversible failures (candidate_void) in processing steps
- Validate that all prerequisite expansions are complete before publication

## Constraints / Guardrails
- Expand only outermost groupings as per tool descriptions
- Avoid reapplying tools already performed by supplier or previous steps
- Ensure required outputs are explicitly generated before publication
- Maintain work unit counts across all processing steps

## Output
Successful publication of worksheet with validated group expansions and required outputs
