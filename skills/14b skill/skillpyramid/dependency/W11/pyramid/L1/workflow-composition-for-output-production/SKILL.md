---
name: workflow-composition-for-output-production
description: |
  High-level pattern for composing processing steps to produce target outputs with prerequisite validation
---

# Workflow Composition for Output Production with Prerequisite Validation

## Purpose
Define a structured approach to produce specific outputs by composing lower-level processing steps while validating dependencies and ensuring compliance with acceptance rules.

## When to Use
When the target is to generate a specific output (e.g., `output:treat_core`, `output:assemble_unit`) or deliver a product requiring multiple validated outputs, and the workflow involves sequential processing with dependency checks.

## Inputs / Expected Context
- Target output(s) required (e.g., `output:form_core`, `output:package_unit`)
- Starting stock containing pre-existing outputs or raw materials
- Available tools matching the required processing steps

## Workflow
1. **Identify required outputs** based on the target (e.g., `output:tune_unit` for a product-orion).
2. **Validate prerequisites** via inspection to confirm starting stock and available outputs.
3. **Execute processing steps** in a sequence that satisfies dependencies (e.g., `form_core` before `assemble_unit`).
4. **Reinspect** after each step to confirm outputs are generated and prerequisites are met.
5. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders once all required outputs are validated.

## Verification
- Confirm all required outputs are present in `available_outputs` after processing.
- Ensure no repeated operations that would scrap the workpiece.
- Validate submission success via `finish_work_order` or `deliver` without errors.

## Constraints / Guardrails
- Processing steps must be executed in an order that satisfies dependencies (e.g., `activate_joint` before `shape_joint`).
- Reusing pre-existing outputs in starting stock avoids redundant processing.
- Submitting before all required outputs are validated results in failure.

## Output
A completed workpiece with all target outputs validated and submitted via the appropriate tool (`finish_work_order` or `deliver`).
