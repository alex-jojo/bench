---
name: dependency-w01-r14
description: |
  Validate that shape_joint is completed before executing assemble_unit
---

# Prerequisite Validation for Assemble Unit

## Purpose
Ensure the output of shape_joint is available before executing assemble_unit

## When to Use
Before executing assemble_unit when shape_joint is explicitly required as a prerequisite

## Inputs / Expected Context
- Available_outputs from prior processing steps
- Starting_stock containing required inputs for shape_joint
- Target operation: assemble_unit

## Workflow
1. [reuse skill: direct-tool-execution | when: shape_joint is required | provides: output:shape_joint]
2. Inspect available_outputs to confirm output:shape_joint is present
3. Execute assemble_unit only if output:shape_joint is available

## Verification
- output:shape_joint is present in available_outputs
- assemble_unit execution succeeds without missing_processing_prerequisite errors

## Constraints / Guardrails
- Cannot proceed with assemble_unit without output:shape_joint
- Repeating operations scrapps the workpiece
- Must validate prerequisites before executing dependent operations

## Output
Confirmation that output:shape_joint is available for assemble_unit execution
