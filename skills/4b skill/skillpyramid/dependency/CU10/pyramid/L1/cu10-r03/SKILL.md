---
name: dependency-cu10-cu10-r03
description: |
  **Provisional Skill:**
---

A skill that delegates to the installation-sequence-pattern to install components in required order for achieving font_ready output.

# Sequential Font Installation

## Purpose
A skill that delegates to the installation-sequence-pattern to install components in required order for achieving font_ready output.

## When to Use
When components must be installed in a specific order to achieve font_ready output, and dependencies between components are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve (font_ready)
- List of required components in installation order (install_runtime, install_glyph, install_font)
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: components need to be installed in required order for font_ready | provides: sequential installation with dependency checks for font_ready]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components (install_runtime, install_glyph, install_font) must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The font_ready output is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order (install_runtime → install_glyph → install_font)
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the font_ready output achieved
