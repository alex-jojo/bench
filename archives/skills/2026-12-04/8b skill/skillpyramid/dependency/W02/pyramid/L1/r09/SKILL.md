---
name: dependency-w02-r09
description: |
  Sequential Processing for Product-Nova Assembly using prerequisite validation
---

### Sequential Processing for Product-Nova Assembly

## Purpose
Executes product assembly with sequential processing by reusing prerequisite validation and dependency enforcement from a shared skill.

## When to Use
For Product-Nova assembly workflows with a pre-existing treated core, requiring strict sequential execution of operations and dependency validation.

## Inputs / Expected Context
- Starting stock containing `output:treat_core`
- Defined operation sequence: `activate_joint` → `calibrate_bench` → `form_core` → `shape_joint` → `assemble_unit` → `tune_unit`
- Access to inspection tools for verifying intermediate results
- Acceptance rules requiring `finish_work_order` submission with all outputs

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: "validate dependency chain" | provides: "prerequisite validation and sequence enforcement"]
2. Execute operations in dependency order using available_outputs
3. Perform intermediate inspections to confirm processing completion
4. Submit via `finish_work_order` when all required outputs are available

## Verification
- Confirm prerequisite validation reference is properly established
- Ensure operations execute in dependency order without parallel execution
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
