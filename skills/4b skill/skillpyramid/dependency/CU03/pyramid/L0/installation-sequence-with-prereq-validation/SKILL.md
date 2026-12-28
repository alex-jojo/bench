---
name: installation-sequence-with-prereq-validation
description: |
  Manages installation of components in a specified order with prerequisite validation before finalizing the required output.
---

# Installation Sequence with Prerequisite Validation

## Purpose
Ensures components are installed in a defined sequence, validating prerequisites before proceeding to the next step.

## When to Use
When a specific installation order is required, and each component depends on prior installations.

## Inputs / Expected Context
- Required output (e.g., `export_ready`, `font_ready`, `print_ready`)
- List of components to install in sequence
- Available outputs (from `available_outputs`)

## Workflow
1. **Prerequisite Check**: Verify that all components prior to the current one are installed and ready.
2. **[reuse skill: installation-sequence-with-prereq-validation | when: prerequisite check passed | provides: install component]**: Execute the installation of the current component using the validated sequence.
3. **Update Outputs**: Add the newly installed component to `available_outputs`.
4. **Repeat**: Proceed to the next component in sequence until the required output is achieved.
5. **Final Submission**: Submit when all required outputs are confirmed.

## Verification
- Check that `available_outputs` includes all installed components in the correct order.
- Confirm the required output is present and no irreversible failures occurred.

## Constraints / Guardrails
- Install components only in the specified sequence.
- Prerequisites must be installed before proceeding to the next step.
- Missing prerequisites void the installation and end the order.

## Output
The required output (e.g., `export_ready`, `font_ready`, `print_ready`) is achieved through the validated installation sequence.
