# Generate Account Index from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` deliverable by first ensuring `source_rows` are available through period expansion, then applying the `index_accounts` tool.

## Possible Strategies
1. Check if `source_rows` are already present in starting_stock.
2. If not, expand the period group to unlock `source_rows`.
3. Apply `index_accounts` to produce `account_index`.
4. Verify output availability and publish.

## Retrieved Lessons
- **expand-group-for-output-materialization**: Direct output generation pattern for group expansions.
- **dependency-r04-r09**: Workflow to unlock `source_rows` via period expansion before indexing.
- **dependency-r04-r01**: Guardrails for ensuring prerequisites are met before processing.

## Execution Checklist
1. **Inspect** the worksheet to confirm `source_rows` are present in `available_outputs`.
   - If missing, proceed to step 2.
2. **Expand period** using `expand_period` to generate `period_expanded` and unlock `source_rows`.
   - This step is required if `source_rows` are not already available.
3. **Apply `index_accounts`** to produce the `account_index` output.
   - Ensure `source_rows` are present before executing this step.
4. **Verify** that `account_index` is available in `available_outputs`.
5. **Publish** the worksheet to finalize the deliverable.

## Cautions
- Do not apply `index_accounts` without first ensuring `source_rows` are available.
- Monitor work unit consumption (1 unit for `expand_period`, 1 unit for `index_accounts`).
- If `source_rows` are already in starting_stock, skip the period expansion step.
- Avoid redundant expansions if `account_index` is already available.

Current observations and environment feedback always override this skill.