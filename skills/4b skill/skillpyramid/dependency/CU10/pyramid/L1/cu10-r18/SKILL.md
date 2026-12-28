---
name: dependency-cu10-cu10-r18
description: |
  **Provisional Skill:** Manages installation sequence for screen_ready with dependency checks using standardized patterns
---

# Sequential Component Installation for Screen Ready

## Purpose
Manages installation sequence for screen_ready with dependency checks using standardized patterns

## When to Use
When components must be installed in a specific order to achieve screen_ready, and dependencies between components are defined by the system rules

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve (screen_ready)
- List of required components in installation order (screen)
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: components must be installed in specific order | provides: sequential installation with dependency checks]
3. [install_screen] Install screen component following the pattern's sequence requirements
4. [inspect] Verify that all required components are installed and available
5. [submit_installation] Submit the work image when all target outputs are ready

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
