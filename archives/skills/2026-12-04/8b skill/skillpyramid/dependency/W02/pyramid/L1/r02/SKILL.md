---
name: dependency-w02-r02
description: |
  Form core directly when treated core is available, using sequential prerequisite validation
---

### Skill: Form Core Directly When Treated Core is Available  
**Supported Rules**:  
- If the target is `output:form_core` and `output:treat_core` is already in `starting_stock`, then `form_core` is the sole required processing step.  
- Inspection confirms availability of prerequisites and outputs, ensuring no redundant operations.  
- Submission via `finish_work_order` completes the task optimally when the target output is achieved.  

**Applicability**:  
This rule applies to work orders explicitly requiring `output:form_core` with `output:treat_core` pre-existing in stock. It avoids unnecessary steps like calibrating, shaping joints, or assembling, which are irrelevant to the core-forming goal.  

**Unresolved Cases**:  
- If the target required additional steps (e.g., packaging or tuning), this rule would not apply.  
- If `output:treat_core` were missing, the trajectory would need to first execute `treat_core`.  

**Observations**:  
- The trajectory confirmed `output:treat_core` was present in starting stock.  
- `form_core` was executed directly, producing the required output.  
- Inspection validated the formed core’s availability before submission.  
- The episode succeeded with minimal calls, avoiding over-processing.  

**Excluded Possibilities**:  
- The evidence rules out the need for `calibrate_bench`, `shape_joint`, or `assemble_unit` in this context.  
- The trajectory does not test whether `form_core` requires additional inputs beyond the treated core.

## Purpose
Form the core directly when treated core is available, using sequential prerequisite validation to ensure proper workflow.

## When to Use
For work orders requiring `output:form_core` with `output:treat_core` already in starting stock, ensuring no redundant operations.

## Inputs / Expected Context
- `output:treat_core` must be present in `starting_stock`
- Access to inspection tools for verifying prerequisites
- Validated sequence of operations via [reuse skill: sequential-prerequisite-validation | when: prerequisite validation | provides: sequential dependency enforcement]

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: prerequisite validation | provides: sequential dependency enforcement]
2. Execute `form_core` directly as the sole required processing step
3. Inspect available_outputs to confirm formed core availability
4. Submit via `finish_work_order` when target output is achieved

## Verification
- Confirm prerequisite validation succeeded via inspection
- Ensure `form_core` execution produced the required output
- Validate submission tool aligns with acceptance rules
- Confirm no missing_processing_prerequisite errors occur

## Constraints / Guardrails
- **Strict Order Enforcement**: Prerequisite validation must complete before core formation
- **No Parallel Execution**: Core formation cannot occur without validated prerequisites
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence
- **Resource Management**: Work units are consumed per operation and cannot be reused

## Output
A formed core (`output:form_core`) meeting the target's acceptance criteria, ready for submission
