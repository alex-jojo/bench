# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured worksheet processing to deliver original postings with period, store, source account, and signed amount per row.

## Possible Strategies
1. Expand store group to generate source_rows (key prerequisite)
2. Validate deliverable completeness through inspection
3. Publish when required output matches target

## Retrieved Lessons
- From **dependency-r06-r08**: Expanding the store group (`expand_store`) is critical for generating `source_rows` as confirmed by trajectory R08.
- From **data-preparation-output-workflow**: Structured dependency management ensures prerequisite outputs are available before publication.
- From **dependency-r06-r10**: While period/store expansion sequences are sometimes required for mapping, this task only needs store expansion for source_rows.

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to generate `store_expanded` and unlock `source_rows` (consumes 1 work unit)
2. **Verify Output**: Use `inspect` to confirm `source_rows` appears in available_outputs (no work unit cost)
3. **Publish**: Submit via `publish` when `source_rows` matches deliverable requirements (no work unit cost)

## Cautions
- Avoid redundant operations: `expand_account`/`expand_period` are unnecessary for this deliverable
- Work unit constraints: Only 3 available, but this path uses 1 (expand_store) + 0 (inspect/publish)
- Single-use operations: Reusing `expand_store` would void the candidate
- Publication dependency: Must ensure `source_rows` exactly matches the required output before publishing

Current observations and environment feedback always override this skill.