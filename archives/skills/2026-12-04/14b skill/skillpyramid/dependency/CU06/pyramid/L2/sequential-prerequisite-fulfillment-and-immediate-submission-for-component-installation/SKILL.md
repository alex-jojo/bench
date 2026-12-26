---
name: sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation
description: |
  High-level pattern for installing components with sequential dependencies, ensuring prerequisites are met in order and submitting immediately upon achieving the required output.
---

# Sequential Prerequisite Fulfillment and Immediate Submission for Component Installation

## Purpose
Define a generalized workflow for installing components that depend on prior installations, ensuring prerequisites are met in sequence and submitting immediately upon achieving the required output.

## When to Use
Apply this pattern when installing components that depend on prior installations, such as Font, Text, PDF, or Screen. Use when the required output cannot be achieved without fulfilling specific prerequisite components in a defined order.

## Inputs / Expected Context
- A target output (e.g., `text_ready`, `pdf_ready`, `screen_ready`) that depends on intermediate components.  
- A starting image with pre-existing components (e.g., `runtime_ready` from `starting_stock`).  
- No prior installation of the required output or its dependencies.

## Workflow
1. **Identify Required Output**: Determine the final component to install (e.g., `text_ready`).  
2. **Resolve Dependencies**: Identify prerequisite components (e.g., `glyph_ready`, `font_ready`) based on observed patterns or tool descriptions.  
3. **Install in Sequence**: Install prerequisites in the correct order, reusing existing outputs if available.  
4. **Verify Availability**: Confirm each prerequisite is present in `available_outputs` before proceeding.  
5. **Install Target Component**: Execute the final installation step for the required output.  
6. **Submit Immediately**: Use `submit_installation` as soon as the required output is confirmed in `available_outputs`.

## Verification
- All prerequisites are installed in sequence without voiding the image.  
- The required output is present in `available_outputs` before submission.  
- No extraneous components are installed after achieving the goal.

## Constraints / Guardrails
- Installing a component without its prerequisites will void the image irreversibly.  
- Submit immediately after achieving the required output to avoid unnecessary steps.  
- Avoid installing components not required for the target output, as they may introduce untested dependencies.

## Output
A work image with the required output (e.g., `text_ready`, `pdf_ready`) confirmed in `available_outputs`, submitted immediately after installation.
