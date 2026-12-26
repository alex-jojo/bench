# Account Index Handoff Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-indexing-workflow to deliver the batch index linking each source account code to its supplier record key.

## Possible Strategies
Follow a hierarchical workflow: expand account groups, attach dictionaries, then index accounts. Prioritize direct indexing when prerequisites are met, as shown in trajectory R04.

## Retrieved Lessons
- **dependency-r02-r04**: Direct indexing is possible when base_worksheet and dictionary_attached are present, bypassing expansion steps (confirmed in R04).
- **dependency-r02-r13**: Expand_account must precede index_accounts to avoid voiding the candidate (failure in R13).
- **hierarchical-data-materialization-workflow**: Suggests sequential expansion-indexing-aggregation patterns for nested data.

## Execution Checklist
1. **Verify account expansion**: If `account_expanded` is missing, call `expand_account` to unlock nested account data (required for source_rows).
2. **Attach dictionary**: If `dictionary_attached` is missing, call `load_dictionary` to provide reference data for indexing.
3. **Generate index**: Execute `index_accounts` to create `account_index` (the required output).
4. **Publish**: Confirm `account_index` exists in available_outputs, then use `publish` to complete the order.

## Cautions
- Avoid reusing single-use operations like `expand_account` after they've been applied.
- Ensure `dictionary_attached` is present before calling `index_accounts` (trajectory R19 shows indexing fails without it).
- If `source_rows` is missing after expansion, revisit expansion steps or check for unmet prerequisites.

Current observations and environment feedback always override this skill.