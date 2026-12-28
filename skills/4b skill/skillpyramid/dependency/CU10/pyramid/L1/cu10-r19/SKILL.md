---
name: dependency-cu10-cu10-r19
description: |
  **Provisional Skill:**
---

Delegates sequential component installation to a reusable pattern to achieve `text_ready`, ensuring dependencies are met through standardized workflow.

# Sequential Component Installation for text_ready

## Purpose
Delegate component installation sequence to a standardized pattern to achieve `text_ready`, ensuring dependencies are met through verified workflow.

## When to Use
When components must be installed in a specific order to achieve `text_ready`, and dependencies between components are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve: `text_ready`
- List of required components in installation order: `runtime`, `glyph`, `font`, `text`
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: target output is text_ready | provides: installation sequence pattern]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- All required components must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output `text_ready` is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order: `runtime`, `glyph`, `font`, `text`
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with all required components installed in the specified sequence, and the target output `text_ready` achieved
