---
name: product-processing-workflow
description: |
  High-level abstraction of sequential tool usage for product validation workflows.
---

# Product-Processing Workflow

## Purpose
Guidance for composing lower-level skills into structured product validation workflows.

## When to Use
When sequential tool usage and dependency chains are required for product validation tasks.

## Inputs / Expected Context
- Starting stock containing core and joint components
- Target product acceptance criteria
- Available processing tools and their dependencies

## Workflow
1. Core Preparation: Treat and form core components (treat_core → form_core)
2. Joint Preparation: Activate and shape joints (activate_joint → shape_joint)
3. Assembly: Combine core and joint components (assemble_unit)
4. Calibration: Prepare fixtures (calibrate_bench)
5. Tuning: Optimize components (tune_unit)
6. Packaging: Finalize product packaging (package_unit)
7. Submission: Verify all outputs meet acceptance criteria (deliver)

## Verification
- All required outputs from acceptance criteria are present
- Sequential processing steps are completed without failure
- Final submission meets product validation standards

## Constraints / Guardrails
- Each processing step is single-use and irreversible
- Missing prerequisites result in workflow failure
- Acceptance criteria must include all required outputs
- Tool dependencies must be respected in execution order

## Output
Structured product validation workflow with sequential tool usage and dependency chains
