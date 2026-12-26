# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data mapping to produce `mapped_rows` with reporting lines assigned to original postings

## Possible Strategies
1. Expand store groups to reveal source_rows
2. Index accounts to create account_index
3. Map lines using source_rows and account_index
4. Publish when mapped_rows is available

## Retrieved Lessons
- Expanding account/period/store groups reveals source_rows (dependency-r06-r08)
- map_lines is central to reporting-line detail delivery (dependency-r06-r10)
- Indexing and expansion are prerequisites for mapping (dependency-r06-r05)

## Execution Checklist
1. [Check] Confirm source_rows availability through inspect
2. [If missing] Execute expand_store to unlock source_rows
3. [Check] Verify account_index exists (via inspect)
4. [If missing] Execute index_accounts using account_expanded
5. [Execute] Apply map_lines to assign reporting lines to source_rows
6. [Verify] Confirm mapped_rows appears in available_outputs
7. [Finalize] Execute publish when deliverable requirements are met

## Cautions
- Avoid unnecessary aggregation operations
- Ensure work_units ≥ 3 (for expand_store, index_accounts, map_lines)
- Do not attempt map_lines without both source_rows and account_index
- Verify expand_store is required even if account_expanded is present

Current observations and environment feedback always override this skill.