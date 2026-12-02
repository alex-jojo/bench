# Assign Reporting Lines to Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source rows to generate the required output 'mapped_rows' for the "Reporting-line detail" task, ensuring minimal processing and valid workflow.

## Possible Strategies
1. Confirm that the source_rows are available in the worksheet.
2. Use the index_accounts tool to build the batch index linking source accounts to supplier record keys.
3. Expand the period group using expand_period to open the exposed period group.
4. Apply the map_lines tool to assign a reporting line to each original posting.
5. Publish the worksheet once the required output 'mapped_rows' is generated and validated.

## Retrieved Lessons
- **index_accounts**: Builds the batch index necessary for mapping lines, as confirmed by the trajectory where it precedes map_lines.
- **expand_period**: Opens the period group, which is required for the mapping process, as shown in the successful trajectory.
- **map_lines**: Directly produces 'mapped_rows' when applied after index_accounts and expand_period, as validated by the trajectory.
- **publish**: Submits the worksheet for the deliverable once the required output is present, as confirmed by the successful publication.

## Execution Checklist
1. **Check for source_rows**: Ensure 'source_rows' are available in the worksheet. If not present, generate them through the base worksheet's supplier batch.
2. **Execute index_accounts**: If 'account_index' is missing, run the index_accounts tool to build the batch index.
3. **Expand the period group**: If 'period_expanded' is missing, use expand_period to open the period group.
4. **Apply map_lines**: Assign a reporting line to each original posting using the map_lines tool, ensuring it is applied after index_accounts and expand_period.
5. **Publish**: Submit the worksheet for the deliverable once 'mapped_rows' is generated and validated. Confirm that the worksheet meets the target criteria before publishing.

## Cautions
- Ensure all prerequisites (source_rows, account_index, period_expanded) are met before applying map_lines to avoid voiding the candidate.
- Avoid redundant operations that could invalidate the worksheet, such as reapplying tools that have already been used.
- If 'dictionary_attached' is missing, ensure it is attached before proceeding with mapping, though this is not strictly required in this task.
- Monitor remaining work units and release candidates to avoid exceeding limits during processing.