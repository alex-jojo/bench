# Source Row Materialization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Materialize source_rows containing period, store, source account, and signed amount data for worksheet publication

## Possible Strategies
1. Expand the store group to unlock source_rows (per dependency-r05-r20)
2. Validate source_rows availability through inspection
3. Publish when source_rows meet deliverable criteria

## Retrieved Lessons
- **dependency-r05-r20**: Store expansion is critical for source_rows materialization. In trajectory R20, `expand_store` made `source_rows` available, though publication failed for other reasons.
- **expansion-tool-selection-and-application-for-output-materialization**: Systematically select expansion tools based on required outputs. For `source_rows`, `expand_store` is the appropriate tool.
- **group-expansion-output-materialization**: Correct expansion sequence unlocks required data. Store group expansion is necessary to make source_rows accessible.

## Execution Checklist
1. [Inspect] Confirm `source_rows` is missing from available outputs
2. [Expand Store] Apply `expand_store` to unlock store group data
3. [Inspect] Verify `source_rows` is now available in worksheet outputs
4. [Publish] Submit worksheet when `source_rows` meets deliverable specifications

## Cautions
- Avoid redundant expansions that consume work units
- Verify group expansion prerequisites before applying tools
- Ensure `source_rows` format matches deliverable specifications (period, store, account, signed amount)
- Publication may fail if `source_rows` data is incomplete despite being available

Current observations and environment feedback always override this skill.