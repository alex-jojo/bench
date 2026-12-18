---
name: dependency-r11-r14
description: |
  Avoid redundant dictionary load and ensure proper group expansion sequence for mapping workflows
---

# Provisional Skill: Avoid Redundant Dictionary Load When Already Attached

## Purpose
Prevent redundant dictionary loading operations while ensuring group expansions occur before mapping steps in workflows requiring source data linkage.

## When to Use
When processing workflows that require:
1. Checking for preloaded dictionary attachment
2. Expanding single groups (account, store, or period) via reusable operations
3. Mapping lines to source rows before aggregation

## Inputs / Expected Context
- Worksheet with supplier batch and starting_stock containing `dictionary_attached`
- Deliverables requiring group expansion followed by line mapping
- No prior dictionary loading operations

## Workflow
1. **Check Dictionary Status**: Verify `dictionary_attached` exists in `starting_stock` or `available_outputs` to avoid redundant `load_dictionary` calls
2. **Expand Group**: [reuse skill: direct-group-expansion | when: expand group | provides: expand group] - Delegate group expansion to specialized skill
3. **Map Lines**: Execute `map_lines` after group expansion to establish data linkage
4. **Critical Path**: Ensure `map_lines` completes before `aggregate` or `publish` to satisfy deliverables

## Verification
- Confirm `dictionary_attached` exists before any loading operations
- Validate group expansion output (account_expanded/store_expanded/period_expanded) appears in `available_outputs`
- Ensure `map_lines` executes after group expansion but before final aggregation/publishing

## Constraints / Guardrails
- **No Dictionary Redundancy**: Must check for `dictionary_attached` before calling `load_dictionary`
- **Order Dependency**: Group expansion must precede line mapping in workflows requiring source_rows
- **Reuse Requirement**: Must delegate group expansion to `direct-group-expansion` for atomic operation separation
- **Critical Path**: Missing `map_lines` will prevent successful publication of `source_rows`

## Output
Worksheet with expanded group output and mapped source rows, ready for aggregation or direct publication
