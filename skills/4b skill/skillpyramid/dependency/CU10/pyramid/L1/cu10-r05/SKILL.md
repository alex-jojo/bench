---
name: dependency-cu10-cu10-r05
description: |
  **Provisional Skill:**
---

A specialized implementation of the installation sequence pattern focusing on the dependency between runtime_ready and glyph_ready components.

# Sequential Component Installation for Glyph Output

## Purpose
Enforce the installation sequence pattern specifically for the dependency between runtime_ready and glyph_ready components, ensuring proper prerequisite fulfillment.

## When to Use
When implementing the installation sequence pattern for the specific dependency chain involving runtime_ready and glyph_ready components.

## Inputs / Expected Context
- Available outputs from the current image
- Target output: glyph_ready
- Component sequence: [runtime_ready, glyph_ready]
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: component installation sequence | provides: sequential installation with dependency checks]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

## Verification
- runtime_ready must be installed before glyph_ready
- All components in the sequence must be present in available_outputs
- No installation steps were voided due to missing prerequisites
- The target output (glyph_ready) is explicitly present in available_outputs

## Constraints / Guardrails
- Components must be installed in the specified order: runtime_ready → glyph_ready
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with runtime_ready installed first, followed by glyph_ready, and the target output (glyph_ready) achieved through the installation sequence pattern
