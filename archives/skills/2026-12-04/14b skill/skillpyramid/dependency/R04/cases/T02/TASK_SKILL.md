# Dictionary Attachment for Batch Handoff

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete dictionary attachment workflow for worksheet handoff when the required output is explicitly `dictionary_attached`.

## Possible Strategies
Directly apply `load_dictionary` to generate the required output since no further processing is mandated by the deliverable. Avoid unnecessary expansion operations when the deliverable does not require them.

## Retrieved Lessons
- **expand-group-for-output-materialization**: Demonstrates direct output generation when deliverable explicitly targets that output (e.g., `store_expanded`, `account_expanded`, `period_expanded`). This pattern is adapted for `dictionary_attached` by using `load_dictionary` instead of expansion tools.
- **dependency-r04-r19**: Confirms dictionary attachment requires direct use of `load_dictionary` when deliverable targets `dictionary_attached`, with no prerequisites like `mapped_rows` or `account_index`.
- **dependency-r04-r04**: Reinforces that `load_dictionary` should be used directly for `dictionary_attached` output, preserving compatibility with other workflows.

## Execution Checklist
1. Confirm worksheet contains supplier's batch (`base_worksheet`) from starting_stock
2. Verify `dictionary_attached` is not already present in available_outputs
3. Apply `load_dictionary` tool to generate `dictionary_attached` output
4. Confirm `dictionary_attached` appears in available_outputs
5. Use `publish` to submit completed worksheet

## Cautions
- Do not apply expansion operations (`expand_account`, `expand_period`, etc.) when deliverable explicitly targets `dictionary_attached`
- Verify work units availability (minimum 1 required) before executing `load_dictionary`
- Do not assume dictionary is already attached - check initial observation first
- If `dictionary_attached` is already present, skip to publication step
- Work unit constraints: This operation consumes 1 work unit, leaving 1 remaining for potential verification steps

Current observations and environment feedback always override this skill.