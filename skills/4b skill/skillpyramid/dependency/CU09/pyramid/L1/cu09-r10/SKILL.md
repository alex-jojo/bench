---
name: dependency-cu09-cu09-r10
description: |
  **Provisional Skill:**
---

This skill addresses scenarios where `pdf_ready` installation fails due to missing prerequisites, leveraging the shared sequential component installation pattern to ensure proper dependency resolution.

# Provisional Skill: PDF Installation with Dependency Check

## Purpose
Handle `pdf_ready` installation failures by enforcing a sequential component installation sequence to meet prerequisite requirements.

## When to Use
When `pdf_ready` cannot be installed due to missing dependencies, and a standardized installation sequence is required to resolve prerequisites.

## Inputs / Expected Context
- Target output: `pdf_ready`
- Sequence of components: [runtime, glyph, font, layout, text, export]
- Available outputs from the current image

## Workflow
[reuse skill: sequential-component-installation | when: target output is pdf_ready | provides: ordered component installation sequence]
1. Verify the target output (`pdf_ready`) requires the sequence [runtime, glyph, font, layout, text, export]
2. Execute the shared installation sequence to ensure all prerequisites are met
3. Confirm `pdf_ready` is present in available_outputs after installation
4. Submit the work order when all required outputs are achieved

## Verification
- The shared installation sequence completes successfully
- `pdf_ready` is present in available_outputs
- All components in the sequence are installed in the correct order

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the prerequisites for `pdf_ready`, ensuring the target output is achievable.
