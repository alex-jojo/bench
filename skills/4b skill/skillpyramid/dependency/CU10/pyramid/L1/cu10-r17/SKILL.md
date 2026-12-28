---
name: dependency-cu10-cu10-r17
description: |
  **Provisional Skill:**
---

To achieve `screen_ready`, delegate to the installation sequence pattern for ordered component installation.

# Sequential Component Installation for Screen Ready

## Purpose
Achieve `screen_ready` by delegating to the installation sequence pattern for ordered component installation.

## When to Use
When components must be installed in a specific order to achieve `screen_ready`, and dependencies between components are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve: `screen_ready`
- List of required components in installation order: `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_screen`
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: screen_ready | provides: installation sequence pattern]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output `screen_ready` is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the target output `screen_ready` achieved
