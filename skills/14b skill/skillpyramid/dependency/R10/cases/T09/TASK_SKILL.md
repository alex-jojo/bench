# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data processing to generate source_rows containing original postings with period, store, source account, and signed amount when they are not present in the starting stock

## Possible Strategies
Validate worksheet state first, expand account groups to materialize source_rows, then publish immediately when source_rows are available and no further processing is required

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensure operations follow dependency validation to prevent voiding candidates
- **dependency-r10-r08**: Account expansion enables source row materialization when required output is source_rows
- **dependency-r10-r20**: If source_rows is available and no further processing is required, publish immediately to minimize calls

## Execution Checklist
1. [inspect] Verify worksheet state and available outputs (free operation)
2. [expand_account] Execute to generate source_rows if missing from starting_stock (consumes 1 work unit)
3. Confirm source_rows is now available in available_outputs
4. [publish] Submit worksheet when source_rows meets deliverable requirements (free operation)

## Cautions
- Avoid redundant expansions (expand_store, expand_period) unless deliverable explicitly requires those groupings
- Verify source_rows availability before publishing to prevent failed submissions
- Respect resource limits: 3 work units and 5 calls available
- Do not apply operations with unmet prerequisites (e.g., map_lines without source_rows)

Current observations and environment feedback always override this skill.