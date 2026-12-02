---
name: dependency-w02-r11
description: |
  Enforces sequential execution of form_core with shape_joint and treat_core prerequisites using shared validation
---

### Dependency Validation for Form Core

## Purpose
Enforces sequential execution of form_core operation requiring completed shape_joint and treat_core prerequisites through shared validation framework.

## When to Use
For work orders targeting output:form_core where shape_joint and treat_core must be completed before form_core, using the sequential-prerequisite-validation framework.

## Inputs / Expected Context
- Starting stock containing output:activate_joint
- Availability of shape_joint and treat_core outputs
- Access to inspection tools for prerequisite verification
- Acceptance rules requiring form_core output

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: form_core requires shape_joint and treat_core | provides: sequential dependency enforcement]
2. Validate availability of shape_joint and treat_core outputs
3. Execute form_core operation after confirmed prerequisites
4. Inspect available_outputs to confirm form_core completion
5. Proceed to submission when all acceptance rule outputs are available

## Verification
- Confirm shape_joint and treat_core are present in available_outputs
- Ensure form_core executes after both prerequisites
- Validate no missing_processing_prerequisite errors occur
- Confirm submission tool aligns with acceptance rules

## Constraints / Guardrails
- **Strict Order Enforcement**: form_core cannot execute without both prerequisites
- **No Parallel Execution**: Prerequisites must complete sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence
- **Resource Management**: Work units are consumed per operation and cannot be reused

## Output
A validated form_core output meeting the target's acceptance criteria, ready for submission
