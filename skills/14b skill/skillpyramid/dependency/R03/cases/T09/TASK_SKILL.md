# Source Posting Register Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows output containing one original posting per row with period, store, source account, and signed amount through hierarchical data preparation

## Possible Strategies
1. Expand store, account, and period groups sequentially to unlock source data
2. Verify source_rows availability through inspection
3. Submit via publish when deliverable criteria are met

## Retrieved Lessons
- **dependency-r03-r08**: Expanding store, account, and period groups sequentially enables source_rows availability
- **data-preparation-hierarchical-workflow**: Group expansion must precede mapping/aggregation steps
- **dependency-r03-r20**: Period expansion is critical for source row materialization

## Execution Checklist
1. [Expand store group] Use `expand_store` to unlock store-related data (consumes 1 work unit, 1 call)
2. [Expand account group] Use `expand_account` to materialize account codes (consumes 1 work unit, 1 call)
3. [Expand period group] Use `expand_period` to activate period context (consumes 1 work unit, 1 call)
4. [Verify availability] Use `inspect` to confirm source_rows is in available_outputs
5. [Submit deliverable] Use `publish` when source_rows meets deliverable specifications (0 work unit cost)

## Cautions
- Avoid redundant expansions (single-use processing voids candidate)
- Work units are strictly limited (3 total available)
- Ensure all three expansions complete before verification
- Confirm source_rows contains required fields (period, store, account, signed amount)
- Publication fails if deliverable outputs are incomplete

Current observations and environment feedback always override this skill.