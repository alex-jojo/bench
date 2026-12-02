---
name: dependency-cu01-cu01-r13
description: |
  **Provisional Skill:**
---

To achieve `print_ready`, delegate to the shared installation sequence for common components and then install raster and print components.

# Component Installation for Print Readiness

## Purpose
Delegate to a shared installation sequence for common components and then install raster and print components to achieve `print_ready`.

## When to Use
When installing components that require a shared installation sequence for prerequisites followed by specific components for print readiness.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., print_ready)

## Workflow
1. [reuse skill: installation-sequence-core | when: required output is print_ready | provides: installation sequence for common components]
2. Install raster component
3. Install print component
4. Submit installation when all required outputs are ready

## Verification
- Shared sequence components are installed in order
- Raster and print components are installed after shared sequence
- Required output (`print_ready`) is present in available_outputs
- No missing prerequisites during installation

## Constraints / Guardrails
- Shared sequence must be installed in full before proceeding
- Components must be installed in the specified order
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation sequence that enables `print_ready` through shared prerequisites and specific components
