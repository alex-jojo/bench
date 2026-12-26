# Product-Solis Manufacturing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis unit by validating prerequisites and executing required processing steps in optimal sequence

## Possible Strategies
Verify prerequisites through inspection, execute core-dependent operations in sequence, validate final product requirements using retrieved validation patterns, and submit via finish_work_order when all acceptance criteria are met

## Retrieved Lessons
- Use prerequisite-validation-for-processing-steps before executing any processing step to avoid workpiece scrapping
- Shape_joint is required for product-solis acceptance (dependency-w03-r04)
- Validate all product-solis required outputs before submission using dependency-w03-r18

## Execution Checklist
1. [Inspect] Confirm treated_core is available in starting_stock
2. [Prerequisite Validation] Check if activate_joint is available in available_outputs
   - If missing: Execute activate_joint (requires 1 work unit)
3. [Prerequisite Validation] Check if shape_joint is available in available_outputs
   - If missing: Execute shape_joint (requires 1 work unit)
4. [Prerequisite Validation] Check if assemble_unit is available in available_outputs
   - If missing: Execute assemble_unit (requires 1 work unit)
5. [Prerequisite Validation] Check if tune_unit is available in available_outputs
   - If missing: Execute tune_unit (requires 1 work unit)
6. [Prerequisite Validation] Check if package_unit is available in available_outputs
   - If missing: Execute package_unit (requires 1 work unit)
7. [Submit] Use finish_work_order to submit product-solis when all required outputs are available

## Cautions
- Avoid redundant processing of already-completed steps (single-use operations)
- Ensure sufficient work units (24 available) for required operations
- Maintain order independence where legal but follow required sequence for shape_joint → assemble_unit
- Always validate prerequisites before executing any processing step to prevent irreversible workpiece scrapping

Current observations and environment feedback always override this skill.