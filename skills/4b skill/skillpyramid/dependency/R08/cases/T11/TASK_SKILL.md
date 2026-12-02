# Source Posting Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to include period, store, source account, and signed amount details using available tools.

## Possible Strategies
1. Expand the store group to get store_expanded.
2. Load the account dictionary to attach account metadata.
3. Map lines to assign reporting lines to original postings.
4. Publish the worksheet once the mapped rows are generated.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential tool application for data mapping and validation.
- **dependency-r08-r10**: Reporting-line mapping requires expanding store, loading dictionary, and mapping lines.

## Execution Checklist
- Call `expand_store` to materialize `store_expanded` (required for mapping).
- Use `load_dictionary` to attach the account dictionary (prerequisite for mapping).
- Apply `map_lines` to assign reporting lines to original postings.
- Confirm `mapped_rows` are generated and call `publish` to finalize the deliverable.

## Cautions
- Avoid reapplying tools that have already been used (single-use processing rule).
- Ensure that all required outputs (`store_expanded`, `dictionary_attached`, `mapped_rows`) are present before publishing.
- Verify the worksheet meets the deliverable criteria (period, store, account, and signed amount details) before calling `publish`.

Current observations and environment feedback always override this skill.