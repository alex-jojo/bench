---
name: dependency-w01-r12
description: |
  Provisional Skill: Shaped Joint Production Prerequisites (Revised)
---

# Shaped Joint Production Prerequisites

## Purpose
Ensure the shaped joint output is produced via direct tool execution after prerequisite validation

## When to Use
When executing the shape_joint operation as part of a multi-step workflow, after prerequisite validation

## Inputs / Expected Context
- All required prerequisites for shape_joint are already validated and available
- Starting_stock contains necessary inputs for shape_joint execution
- Target output explicitly matches output:shape_joint

## Workflow
1. [reuse skill: direct-tool-execution | when: tool execution required | provides: single-output tool execution]
2. Confirm output availability via inspection
3. Submit via finish_work_order when the target output is achieved

## Verification
- Output:shape_joint is available in available_outputs after execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Prerequisites must be validated separately before execution
- Cannot be used for operations requiring intermediate steps or prerequisites
- Repeating the operation scrapps the workpiece

## Output
The shaped joint output (output:shape_joint) produced via direct tool execution
