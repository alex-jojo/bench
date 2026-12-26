---
name: manufacturing-sequential-dependency-workflow
description: |
  High-level pattern for manufacturing tasks with strict sequential dependencies and resource constraints
---

# Manufacturing Workflow with Sequential Dependencies and Resource Constraints

## Purpose  
This abstract skill represents a structured manufacturing workflow where atomic operations must be executed in a specific sequence, with each step depending on the successful completion of prior prerequisites. It captures the hierarchical relationship between core formation, joint activation, calibration, assembly, tuning, and packaging operations, while emphasizing resource constraints and single-use processing.

## When to Use  
Apply this pattern to tasks requiring strict sequential execution of interdependent processing steps, such as product assembly, calibration, or treatment workflows. It is applicable when:  
- Output targets depend on multiple intermediate steps  
- Prerequisite dependencies exist between operations  
- Resource allocation and single-use processing constraints are in effect  

## Inputs / Expected Context  
- Starting stock with initial materials or pre-processed outputs  
- Defined acceptance rules specifying required final outputs  
- Available tools matching the required operations (e.g., `form_core`, `activate_joint`, `calibrate_bench`)  
- Work units sufficient to complete the processing sequence  

## Workflow  
1. **Inspect** the starting stock to identify available outputs and required prerequisites  
2. **Execute operations in sequence**, ensuring each step's prerequisites are met:  
   - Core formation → Core treatment → Joint activation → Joint shaping → Calibration → Assembly → Tuning → Packaging  
   - Reorder independent operations if needed, but maintain required dependencies  
3. **Validate intermediate outputs** after each step using inspection  
4. **Submit** the final product via `deliver` or `finish_work_order` only when all acceptance criteria are satisfied  

## Verification  
- Confirm all required outputs are present in `available_outputs`  
- Ensure no operations were repeated or skipped due to dependency failures  
- Verify that the final submission meets the target product's acceptance rules  

## Constraints / Guardrails  
- Processing steps are single-use; reusing completed operations scrapps the workpiece  
- Prerequisite dependencies must be explicitly satisfied before proceeding  
- Work units must be sufficient to complete the full sequence  
- Independent operations can be reordered but must not violate dependency chains  

## Output  
A completed product meeting all acceptance criteria, with all required intermediate outputs documented in `available_outputs` and verified through inspection.
