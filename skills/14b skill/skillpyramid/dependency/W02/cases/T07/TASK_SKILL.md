# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing workflow to produce and deliver a qualified product by validating prerequisites and executing required processing steps efficiently.

## Possible Strategies
1. Validate prerequisites before executing each tool to prevent irreversible workpiece failure
2. Execute required processing steps in optimal sequence based on observed success patterns
3. Submit via deliver tool after ensuring all acceptance criteria are met

## Retrieved Lessons
- Validate prerequisites before processing (from dependency-w02-r03 and validate-prerequisites)
- Optimal sequence may include assemble_unit and tune_unit (from dependency-w02-r07)
- Reuse validated outputs from starting_stock to minimize processing steps

## Execution Checklist
1. [Inspect] Confirm available outputs include: treated_core, shaped_joint, formed_core, activated_joint
2. [Validate prerequisites] for assemble_unit execution
3. [Execute] assemble_unit to produce assembly-station output
4. [Validate prerequisites] for tune_unit execution
5. [Execute] tune_unit to produce tuning-station output
6. [Deliver] Submit via deliver tool when all required processing is complete

## Cautions
- Avoid repeating completed operations to prevent workpiece scrapping
- Ensure sufficient work units remain for required steps (24 available)
- Verify all acceptance criteria are met before submission
- Do not execute tools without prerequisite validation

Current observations and environment feedback always override this skill.