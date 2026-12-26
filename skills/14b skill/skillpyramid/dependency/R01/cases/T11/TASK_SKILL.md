# Source Posting Register Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a worksheet containing original postings with period, store, source account, and signed amount data as required deliverable output.

## Possible Strategies
1. Expand account group to unlock source_rows (proven prerequisite)
2. Verify source_rows contains required metadata fields
3. Publish worksheet when deliverable is complete

## Retrieved Lessons
- **Account Expansion Prerequisite**: Expanding the account group is required to make source_rows available when deliverables target original postings with source account data (dependency-r01-r08).
- **Mapping Dependency**: The map_lines tool requires source_rows as a prerequisite (dependency-r01-r15).
- **Publication Success Condition**: Publication succeeds when source_rows are present in available_outputs alongside required metadata (dependency-r01-r08).

## Execution Checklist
1. **Expand account group** to generate source_rows (required for deliverable)
   - Use `expand_account` operation
   - Consumes 1 work unit
2. **Verify source_rows availability** via inspection
   - Check if source_rows contains period, store, source account, and signed amount columns
3. **Publish worksheet** when source_rows meets deliverable requirements
   - Use `publish` operation (no work unit cost)

## Cautions
- Avoid redundant expansions: Only expand account group if source_rows is missing
- Monitor work unit budget: Only 2 units available (1 for expansion, 1 for contingency)
- Do not apply map_lines or aggregate unless required by deliverable (may overwrite source_rows)
- Verify source_rows metadata completeness before publication

Current observations and environment feedback always override this skill.