# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` deliverable by directly activating the joint using available starting stock inputs.

## Possible Strategies
1. Confirm starting stock contains required inputs (`treated_core`, `calibrated_fixture`)
2. Execute `activate_joint` processing to produce target output
3. Submit completed work order via `finish_work_order`

## Retrieved Lessons
- **Direct Activation Validity** (dependency-w04-r03): `activate_joint` can be executed independently without prerequisites, as confirmed by successful trajectory where this step was completed third with no prior core/joint processing.
- **Resource Sufficiency**: Starting with 24 work units and 32 calls provides ample capacity for single-step processing and submission.
- **Submission Tool** (dependency-w04-r03): `finish_work_order` is the correct submission tool for local orders requiring named outputs.

## Execution Checklist
- **Initial Verification**: Confirm `treated_core` and `calibrated_fixture` are in starting stock (already satisfied per task instruction)
- **Execute**: `activate_joint` (produces `output:activate_joint`)
- **Finalize**: `finish_work_order` (submits completed target output)

## Cautions
- No prerequisites required for `activate_joint` (tool description explicitly lacks input requirements)
- Avoid unnecessary steps that could consume work units/calls
- Ensure submission occurs only after target output is available in `available_outputs`

Current observations and environment feedback always override this skill.