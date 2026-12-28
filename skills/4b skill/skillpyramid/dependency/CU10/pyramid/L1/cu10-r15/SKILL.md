---
name: dependency-cu10-cu10-r15
description: |
  **Provisional Skill:** Uses a standardized installation sequence pattern to achieve raster_ready
---

# Provisional Skill: Raster Ready via Installation Sequence

## Purpose
Leverages a standardized installation sequence pattern to achieve raster_ready by delegating sequential component installation with dependency checks

## When to Use
When components must be installed in a specific sequence to achieve raster_ready, and dependencies between components are defined by the system rules

## Inputs / Expected Context
- Available outputs from the current image
- Target output: raster_ready
- Component sequence: install_runtime, install_glyph, install_font, install_text, install_raster
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: target output is raster_ready | provides: sequential component installation]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the target output achieved
