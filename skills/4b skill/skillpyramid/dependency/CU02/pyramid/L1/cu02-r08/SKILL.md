---
name: dependency-cu02-cu02-r08
description: |
  **Provisional Skill:** Uses structured dependency installation sequence to achieve required outputs while handling prerequisite constraints.
---

# Provisional Skill: Dependency Installation with Constraints

## Purpose
Leverages a reusable dependency installation sequence to achieve specific outputs while enforcing prerequisite constraints.

## When to Use
When a work order requires installing components in a dependency-ordered sequence with explicit prerequisite dependencies.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (e.g., export_ready, font_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: required output is preview_ready | provides: structured dependency installation]

## Verification
- All components in the sequence must be installed in order
- Final output (e.g., preview_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing the specified output.
