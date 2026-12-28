---
name: dependency-cu10-cu10-r01
description: |
  **Provisional Skill:**
---

To achieve the required output `export_ready`, delegate component installation sequence to a reusable pattern while maintaining dependency checks and submission rules.

# Provisional Skill

## Purpose
A concrete workflow for achieving `export_ready` by delegating sequential component installation to a reusable pattern, ensuring prerequisites are met before each step.

## When to Use
When components must be installed in a specific order to achieve `export_ready`, and dependencies between components are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve (`export_ready`)
- List of required components in installation order: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready`
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: installing components in sequence | provides: installation sequence for target output] 
   - Pass required components: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready`
   - Target output: `export_ready`
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output `export_ready` is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the target output `export_ready` achieved
