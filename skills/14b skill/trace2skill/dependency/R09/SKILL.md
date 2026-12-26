# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing rules from work-order histories. Follow the public task/tool interface, prioritizing these dependencies: 1) Load dictionary first, 2) Expand accounts before indexing, 3) Map lines after prerequisites, 4) Publish only when deliverables are complete.


## Prerequisite Verification
Always inspect the worksheet after each step to confirm exposed groups. Use `inspect` to validate prerequisites before applying operations like `expand_period` or `aggregate`. Verify required dependencies (e.g., `dictionary_attached`, `mapped_rows`) exist in available_outputs before executing operations like `expand_account`.

## Core Processing Sequence
1. **Load dictionary**: Use `load_dictionary` to attach reference data (required for mapping)
2. **Expand groups**: Use `expand_store` → `expand_period` → `expand_account` sequentially to generate `store_expanded`, `period_expanded`, and `source_rows`.
3. **Index accounts**: Apply `index_accounts` to generate `account_index`
4. **Map lines**: Execute `map_lines` on `source_rows` to produce `mapped_rows`
5. **Aggregate**: Use `aggregate` to generate final `store_totals`
6. **Publish**: Submit worksheet only after `store_totals` appears in available_outputs

## Processing Dependencies
- `load_dictionary` must precede all mapping operations
- `expand_store`, `expand_period`, and `expand_account` must complete before indexing or mapping
- `map_lines` must complete before `aggregate`
- `store_totals` must be fully generated before final `publish`

## Validation Checkpoints
- Confirm `dictionary_attached` exists before mapping
- Verify `store_expanded` and `period_expanded` after their respective expansions
- Ensure `source_rows` is available before `map_lines`
- Check `mapped_rows` exists and work_units > 0 before aggregation
- Validate `store_totals` is complete before publishing
- After each step, use `inspect` to confirm outputs in available_outputs
- Never call `map_lines` without first expanding accounts
- Publication requires all target outputs to be fully processed and zero work units remaining


## References
- [Tool-Output Mapping Guide](references/tool-output-mappings.md): Required for understanding which tools produce critical outputs

## Resource Efficiency
- Confirm actual_calls matches minimum_total_calls
- Ensure work_units ≥ 0 through all steps
- Avoid redundant operations that void candidates

## Inspection Mandates
- Run `inspect` after each major step to validate progress toward the target deliverable
- Before irreversible operations, confirm available outputs and remaining work units
- Validate completion against target specifications with a final inspection before publication


## File references/tool-output-mappings.md

---
name: tool-output-mappings
description: Mapping of tools to their produced outputs for workflow dependency skill
---

# Tool-Output Mapping Guide

This reference shows which tools produce required outputs for the workflow dependency skill:

| Tool            | Produced Output         |
|-----------------|-------------------------|
| load_dictionary | dictionary_attached     |
| map_lines       | mapped_rows             |
| aggregate       | store_totals            |
| expand_account  | account_expanded        |
| expand_period   | period_expanded         |
| expand_store    | store_expanded          |
| index_accounts  | account_index           |

