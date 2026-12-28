---
name: sequential-product-validation-workflow
description: |
  High-level guidance for composing lower-level skills into structured product validation workflows with dependency chains and irreversible processing steps.
---

# Sequential Product Validation Workflow

## Purpose
Guidance for composing lower-level skills into structured product validation workflows with sequential tool usage and dependency chains.

## When to Use
When sequential tool usage and dependency chains are required for product validation tasks.

## Inputs / Expected Context
- Starting stock containing core and joint components
- Target product acceptance criteria
- Available processing tools and their dependencies

## Workflow
1. **Core Preparation**: Execute core-related tools (e.g., treat_core → form_core) to generate core outputs.  
2. **Joint Preparation**: Process joints (e.g., activate_joint → shape_joint) to produce joint-related outputs.  
3. **Assembly**: Combine core and joint components using assembly tools (e.g., assemble_unit).  
4. **Calibration**: Use calibration tools (e.g., calibrate_bench) to prepare fixtures.  
5. **Tuning**: Optimize components via tuning tools (e.g., tune_unit).  
6. **Packaging**: Finalize product packaging using packaging tools (e.g., package_unit).  
7. **Submission**: Verify all outputs meet acceptance criteria and submit via delivery tools (e.g., deliver).  

## Verification
- All required outputs from acceptance criteria are present.  
- Sequential processing steps are completed without failure.  
- Final submission meets product validation standards.  

## Constraints / Guardrails
- Each processing step is single-use and irreversible.  
- Missing prerequisites result in workflow failure.  
- Acceptance criteria must include all required outputs.  
- Tool dependencies must be respected in execution order.  

## Output
Structured product validation workflow with sequential tool usage and dependency chains.
