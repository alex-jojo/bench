# Account Expansion and Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver source_rows containing original postings with period, store, source account, and signed amount metadata through account expansion and prerequisite validation.

## Possible Strategies
Validate worksheet state first, expand account groups to expose data, map original postings to reporting lines, and publish when source_rows are complete. Prioritize account expansion as the critical path for source_rows generation.

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Always validate worksheet state and dependencies before executing operations to prevent irreversible failures.
- **dependency-r10-r08**: Account expansion via `expand_account` is necessary to generate source_rows for deliverables requiring original postings.
- **dependency-r10-r20**: If source_rows becomes available and meets deliverable requirements, publish immediately without redundant processing.

## Execution Checklist
1. **[reuse skill: inspect-and-validate-prerequisites]**: Confirm worksheet state, available outputs, and remaining resources before executing any operations.
2. **Expand Account Group**: Execute `expand_account` to generate `source_rows` if it is missing from the worksheet. This operation is critical for fulfilling the deliverable.
3. **Verify Source Rows**: After `expand_account`, confirm `source_rows` is available in `available_outputs` and contains the required period, store, source account, and signed amount metadata.
4. **Publish**: Execute `publish` immediately if `source_rows` meets the deliverable requirements. Avoid redundant operations like `map_lines` or `aggregate` when not required.

## Cautions
- Avoid executing operations that have already been performed by the supplier or during this order, as they will void the candidate.
- Work units are limited (2 available). Prioritize essential operations like `expand_account` and `publish` over non-critical steps.
- Ensure `expand_account` is executed before any mapping or aggregation steps that depend on `source_rows`.
- Final `publish` requires exact output format validation to match the deliverable requirements.

Current observations and environment feedback always override this skill.