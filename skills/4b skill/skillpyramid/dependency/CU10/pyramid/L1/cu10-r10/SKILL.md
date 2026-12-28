---
name: dependency-cu10-cu10-r10
description: |
  **Provisional Skill:**
---

The installation of `pdf_ready` requires the `layout_ready` component to be installed first. This skill delegates to a standardized pattern for sequential component installation with dependency validation.

# Provisional Skill: pdf_ready Installation

## Purpose
Delegate the installation of `pdf_ready` to a standardized sequential installation pattern with dependency checks.

## When to Use
When `pdf_ready` must be installed after `layout_ready` and other prerequisites are met, following the system's installation rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output: `pdf_ready`
- Required components in installation order: `layout_ready`, `pdf_ready`
- Work units available for installation

## Workflow
1. [reuse skill: installation-sequence-pattern | when: installing components in required order | provides: sequential installation with dependency checks]

## Verification
- `layout_ready` is present in available_outputs
- `pdf_ready` is explicitly present in available_outputs
- No installation steps were voided due to missing prerequisites

## Constraints / Guardrails
- Components must be installed in the specified order (`layout_ready` → `pdf_ready`)
- Missing prerequisites void the image and end the order
- Installation of already installed components is invalid
- Submit only when all target outputs are ready

## Output
A work image with `layout_ready` and `pdf_ready` installed in sequence, and `pdf_ready` explicitly present in available_outputs
