# Account Index Generation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a structured data index for account records using direct indexing operations with minimal resource expenditure

## Possible Strategies
Directly apply the index_accounts tool to create the required account_index output, leveraging the pre-existing base_worksheet and verifying output completion through inspection

## Retrieved Lessons
- structured-data-processing-workflow: Modular tool sequencing for structured data tasks requires validating prerequisites before applying operations
- dependency-r12-r06: Reporting-line assignment workflow patterns emphasize direct tool application when prerequisites are met
- data-processing-workflow: Prerequisite validation confirms tool applicability before execution
- dependency-r12-r08: Group expansion patterns show that expansions are only required when source_rows are missing

## Execution Checklist
1. Confirm base_worksheet is available in starting_stock (already provided)
2. Apply index_accounts tool to generate account_index output
3. Use inspect tool to verify account_index is present in available_outputs
4. Execute publish tool when required output is complete

## Cautions
Avoid unnecessary expansion operations (expand_account, expand_store, expand_period) unless source_rows are missing from available_outputs. This task does not require group expansions as the account_index can be generated directly from the base_worksheet.

Current observations and environment feedback always override this skill.