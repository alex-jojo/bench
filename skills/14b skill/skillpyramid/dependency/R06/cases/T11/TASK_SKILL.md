# Worksheet Source Row Revelation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data revelation to deliver source_rows containing original postings with period, store, source account, and signed amount metadata.

## Possible Strategies
Expand period and store groups to unlock source_rows, leveraging existing account_expanded from starting_stock. Verify availability through inspection before final publication.

## Retrieved Lessons
- **dependency-r06-r08**: Sequential expansion of account/period/store groups reveals source_rows, though account is already expanded in this context
- **structured-hierarchical-data-processing**: Standardized workflow for hierarchical data unlocking through expansion and verification
- **dependency-r06-r02**: Period expansion directly produces period_expanded, a prerequisite for source_rows availability

## Execution Checklist
1. **Verify prerequisites**: Confirm base_worksheet and account_expanded are present in starting_stock
2. **Expand period group**: Apply `expand_period` to generate period_expanded (consumes 1 work unit)
3. **Expand store group**: Apply `expand_store` to generate store_expanded (consumes 1 work unit)
4. **Inspect worksheet**: Check if source_rows is now available in available_outputs
5. **Publish deliverable**: Use `publish` when source_rows meets required format (costs 0 work units)

## Cautions
- Avoid redundant expansion of already available account groups
- Verify work unit consumption after each operation (total 2 units for expansions)
- Do not publish before source_rows is fully populated with all required metadata fields
- If source_rows remains unavailable after expansions, consider mapping lines via `map_lines` (requires account_index and source_rows)

Current observations and environment feedback always override this skill.