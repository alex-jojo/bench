# Account Index Generation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-indexing task to produce `account_index` output by directly executing the `index_accounts` operation when the base worksheet is available.

## Possible Strategies
Directly execute `index_accounts` tool to produce required `account_index` output since it is explicitly listed as a production tool for this purpose. No intermediate expansions or mappings are needed for this specific deliverable.

## Retrieved Lessons
- **dependency-r09-r06**: Confirms `index_accounts` is part of standard data processing workflows, though typically followed by mapping operations. This task requires only the indexing step.
- **group-expansion-data-processing-workflow**: Shows `index_accounts` fits into structured data processing sequences, but this task requires no group expansions or dictionary attachments.

## Execution Checklist
1. Verify `base_worksheet` is available in starting_stock (it is explicitly listed)
2. Execute `index_accounts` operation to produce `account_index`
3. Confirm `account_index` appears in available_outputs
4. Use `publish` to submit the worksheet when deliverable is complete

## Cautions
- Ensure `base_worksheet` is available before executing `index_accounts` (already in starting_stock)
- Avoid redundant operations since `index_accounts` is single-use and voids subsequent attempts
- Monitor work_units to ensure sufficient resources remain for final publication (2 units available, 1 needed for processing + 0 for publication)

Current observations and environment feedback always override this skill.