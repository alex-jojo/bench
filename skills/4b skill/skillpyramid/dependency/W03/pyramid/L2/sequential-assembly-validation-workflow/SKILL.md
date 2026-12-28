---
name: sequential-assembly-validation-workflow
description: |
  A high-level framework for orchestrating product assembly through validated prerequisite checks, sequential processing, and final submission.
---

# Sequential Assembly Validation Workflow

## Purpose
A structured approach to assembling products by validating prerequisites, executing processing steps in sequence, and ensuring all required outputs are validated before submission.

## When to Use
When a product requires multiple processing steps with validated prerequisites, and the final submission depends on all intermediate outputs meeting acceptance criteria.

## Inputs / Expected Context
- Starting stock containing pre-supplied outputs (e.g., treated core, calibrated fixture)
- Acceptance rules specifying required outputs for submission
- Work units and available tools for processing

## Workflow
1. **Prerequisite Validation**: Verify all starting stock outputs and intermediate results meet acceptance criteria.  
2. **Sequential Processing**: Execute required processing steps in order, ensuring each step's inputs are validated.  
   - Example: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`  
3. **Intermediate Inspection**: Confirm each processed output is available and valid via `inspect` before proceeding.  
4. **Final Submission**: Validate all required outputs are present and meet acceptance rules before using `finish_work_order` or `deliver`.

## Verification
- All required outputs from acceptance rules are present in `available_outputs`.  
- `inspect` confirms each processed step's output is valid.  
- `finish_work_order` or `deliver` is only used when all prerequisites are met.

## Constraints / Guardrails
- Prerequisites must be validated before processing. Skipping steps or missing prerequisites permanently scraps the workpiece.  
- Processing steps must follow the required sequence; reordering independent operations is allowed but not required.  
- Single-use processing: Repeating completed operations or missing prerequisites results in irreversible failure.  

## Output
A qualified product ready for delivery, validated through sequential processing and prerequisite checks.
