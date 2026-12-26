# Source Posting Expansion and Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate deliverables that require expanding account, period, and store groups to generate source_rows with period, store, source account, and signed amount per row, ensuring minimal processing and valid workflow.

## Possible Strategies
1. **Expand account, period, and store groups** to materialize `account_expanded`, `period_expanded`, and `store_expanded` outputs.
2. **Validate prerequisites** for each expansion (e.g., ensure groups are exposed and expandable).
3. **Publish the worksheet** after all expansions are complete, confirming `source_rows` is available and no conflicting operations have invalidated the worksheet.

## Retrieved Lessons
- **group-expansion-and-publication**: Expand groups (account, store, period) and publish to meet target outputs.
- **dependency-r11-r18**: `period_expanded` is explicitly required for publication; missing it leads to failure.
- **dependency-r11-r08**: All three group expansions (account, store, period) are necessary for successful publication.

## Execution Checklist
1. **Expand account group**: Use `expand_account` to produce `account_expanded`.
2. **Expand period group**: Use `expand_period` to produce `period_expanded`.
3. **Expand store group**: Use `expand_store` to produce `store_expanded`.
4. **Publish**: Use `publish` to submit the worksheet for the deliverable, ensuring `source_rows` is present and no conflicting operations (e.g., aggregation) have invalidated the worksheet.

## Cautions
- Avoid reapplying operations already performed (e.g., `expand_account` if already used).
- Ensure all prerequisites (group expansions) are completed before mapping or publishing.
- Monitor work units and calls to minimize resource usage.
- If `source_rows` is missing after expansions, recheck that all required outputs (`account_expanded`, `period_expanded`, `store_expanded`) are present before publishing.

Current observations and environment feedback always override this skill.