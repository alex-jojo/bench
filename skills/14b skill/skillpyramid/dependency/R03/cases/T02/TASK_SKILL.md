# Dictionary Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete worksheet handoff tasks requiring dictionary attachment (`dictionary_attached`) with minimal processing steps.

## Possible Strategies
Directly attach the account dictionary using `load_dictionary` when missing, then publish immediately upon achieving the required output. Avoid unnecessary expansions that do not impact dictionary attachment.

## Retrieved Lessons
- **dependency-r03-r09** confirms `load_dictionary` is the direct method for achieving `dictionary_attached` when the base worksheet contains exposed groups.
- **dependency-r03-r20** validates that publication should occur immediately after the required output is available, without redundant processing.
- **dependency-r03-r03** reinforces that minimal processing (only essential operations) is optimal for worksheet completion.

## Execution Checklist
1. Confirm `dictionary_attached` is not already present in `available_outputs` (initial observation shows it is missing).
2. Apply `load_dictionary` tool to the worksheet to produce `dictionary_attached`.
3. Verify `dictionary_attached` appears in `available_outputs` after step 2.
4. Execute `publish` tool to submit the worksheet, as the required output is now complete.

## Cautions
- Avoid unnecessary expansions like `expand_account` or `expand_store` since they do not impact dictionary attachment.
- Confirm the base worksheet contains the necessary dictionary data before attempting attachment.
- Monitor work units (2 available) to ensure sufficient resources for final publication (which costs zero work units).

Current observations and environment feedback always override this skill.