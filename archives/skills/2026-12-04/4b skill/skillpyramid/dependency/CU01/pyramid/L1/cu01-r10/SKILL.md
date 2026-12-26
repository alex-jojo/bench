---
name: dependency-cu01-cu01-r10
description: |
  Provisional Skill: Ensures `pdf_ready` is achieved through standardized prerequisite component installation sequences
---

# Component Installation Sequence for PDF Output

## Purpose
Establish a reusable installation order for prerequisite components to ensure `pdf_ready` is achieved through dependency chains.

## When to Use
When installing `pdf_ready` or other outputs that depend on a specific sequence of prerequisite installations.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., `pdf_ready`)

## Workflow
[reuse skill: installation-sequence-core | when: installing components requiring a specific sequence | provides: installation sequence for prerequisite components]

## Verification
- All components in the sequence must be installed in order
- `pdf_ready` must be present in available_outputs after sequence completion
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables `pdf_ready` through prerequisite component installation
