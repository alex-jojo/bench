# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a worksheet to deliver store totals grouped by period, store, and reporting line using minimal calls and work units.

## Possible Strategies
1. Validate prerequisites using inspection before executing any processing step
2. Expand account groups to expose source rows required for mapping
3. Map original postings to reporting lines before aggregation
4. Aggregate totals using period-store-line grouping keys
5. Publish only when store_totals meets delivery requirements

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensure operations follow dependency chains and respect resource limits
- **dependency-r10-r10**: Map_lines requires source_rows from expanded accounts
- **dependency-r10-r17**: Aggregation requires mapped_rows as prerequisite

## Execution Checklist
1. [Inspect worksheet state] Confirm available outputs and remaining resources
2. [Expand account group] If account_expanded is missing, apply expand_account to expose source_rows
3. [Validate source_rows] Confirm source_rows is available before proceeding
4. [Map lines] Execute map_lines to produce mapped_rows (consumes 1 work unit)
5. [Aggregate totals] Execute aggregate with grouping keys (period, store, reporting line) to produce store_totals (consumes 1 work unit)
6. [Publish deliverable] Submit worksheet through publish tool when store_totals meets requirements

## Cautions
- Operations are single-use and void the candidate if reused
- Work units are limited (7 available) and each processing step consumes 1 unit
- Must avoid operations with missing prerequisites (e.g., map_lines needs source_rows)
- Publication only possible when store_totals meets exact delivery requirements

Current observations and environment feedback always override this skill.