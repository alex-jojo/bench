---
name: dependency-cu09-cu09-r06
description: |
  **Provisional Skill:**
---

The installation of `install_print` fails when a prerequisite is missing, even if some dependencies (e.g., `text_ready`, `layout_ready`) are present. This skill delegates to a standardized component installation sequence to ensure prerequisites are met before attempting `install_print`.

# Provisional Skill: Print Installation with Prerequisite Check

## Purpose
Ensure `install_print` is only attempted after all required components are installed in the correct order, preventing voided work orders due to missing prerequisites.

## When to Use
When `install_print` must be installed only after a verified sequence of prerequisite components (e.g., runtime → glyph → font → layout → pdf → raster) is complete.

## Inputs / Expected Context
- A target output (`print_ready`) that depends on a sequence of components
- The list of components required to be installed in order (e.g., runtime, glyph, font, layout, pdf, raster)
- Available outputs from the current image

## Workflow
1. [reuse skill: sequential-component-installation | when: installing print | provides: component sequence]
2. Verify all components in the sequence are installed in the correct order
3. Attempt `install_print`
4. Submit the work order when `print_ready` is confirmed

## Verification
- All components in the sequence are installed in the specified order
- `print_ready` is present in available_outputs
- No voided work order due to missing prerequisites

## Constraints / Guardrails
- The sequence must include all prerequisites for `install_print`
- Components must be installed in the exact order specified by the shared skill
- `install_print` is only attempted after the sequence is complete
- Submit only when `print_ready` is confirmed

## Output
A successfully installed `print_ready` output with no voided work order, ensuring all prerequisites are met via the standardized component sequence.
