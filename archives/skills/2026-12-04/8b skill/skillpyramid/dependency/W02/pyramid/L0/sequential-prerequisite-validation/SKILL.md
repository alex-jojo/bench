---
name: sequential-prerequisite-validation
description: |
  Enforces sequential processing with explicit input-output dependencies through prerequisite validation and dependency enforcement
---

### Sequential Prerequisite Validation

## Purpose
Enforces strict sequential execution of operations with explicit input-output dependencies, ensuring all prerequisites are validated before proceeding to subsequent steps.

## When to Use
For workflows requiring ordered execution of operations where each step's output is a prerequisite for subsequent operations, such as product assembly, calibration, or delivery acceptance.

## Inputs / Expected Context
- A defined sequence of operations with explicit prerequisite relationships
- Availability of starting stock or pre-processed outputs
- Acceptance rules specifying required outputs for submission
- Access to inspection tools for verifying intermediate results

## Workflow
1. **Prerequisite Validation**: Check starting stock for required pre-processed outputs and validate acceptance rules
2. **Sequential Execution**: Execute operations in dependency order, ensuring each step's output is available before proceeding
3. **Intermediate Inspection**: Use inspection to confirm prerequisite completion and available_outputs after each operation
4. **Dependency Enforcement**: Fail if prerequisites are missing, prevent parallel execution of dependent operations
5. **Submission**: Use appropriate tool (finish_work_order or deliver) when all acceptance rule outputs are completed

## Verification
- Confirm prerequisite outputs are present in available_outputs
- Ensure operations are executed in correct dependency order
- Validate submission tool aligns with acceptance rules
- Confirm no missing_processing_prerequisite errors occur

## Constraints / Guardrails
- **Strict Order Enforcement**: Rearranging steps causes prerequisite failures
- **No Parallel Execution**: Dependent operations must execute sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence
- **Resource Management**: Work units are consumed per operation and cannot be reused

## Output
A validated sequence of processed outputs meeting the target's acceptance criteria, ready for submission
