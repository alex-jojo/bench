---
name: sequential-prerequisite-workflow
description: |
  High-level pattern for executing operations in a strict sequence with prerequisite validation and dependency enforcement using a dedicated validation skill
---

### Sequential Prerequisite Workflow

## Purpose
Enforces ordered execution of operations with explicit input-output dependencies by delegating prerequisite validation and dependency enforcement to a specialized skill.

## When to Use
For workflows requiring sequential processing where each operation depends on the output of prior steps, such as product assembly, calibration, or delivery acceptance.

## Inputs / Expected Context
- A defined sequence of operations with explicit prerequisite relationships
- Availability of starting stock or pre-processed outputs
- Acceptance rules specifying required outputs for submission
- Access to inspection tools for verifying intermediate results

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: "prerequisite validation and dependency enforcement" | provides: "strict sequential execution with input-output validation"]
2. Execute operations in dependency order using validated prerequisites
3. Use inspection to confirm available_outputs after each operation
4. Use appropriate tool (finish_work_order or deliver) when all acceptance rule outputs are completed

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
