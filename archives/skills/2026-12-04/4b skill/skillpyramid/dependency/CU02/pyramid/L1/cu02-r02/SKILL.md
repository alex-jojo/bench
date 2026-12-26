---
name: dependency-cu02-cu02-r02
description: |
  **Provisional Skill:** Delegates to structured installation sequence with dependency constraints to ensure proper component ordering
---

# Provisional Skill: Dependency Sequence Enforcement

## Purpose
Enforces dependency constraints by delegating to a structured installation sequence skill that handles component ordering requirements.

## When to Use
When installing components with explicit prerequisite dependencies, particularly for export_ready requiring layout_ready.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (e.g., export_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: installing export_ready | provides: dependency-ordered installation]

## Verification
- All components in the sequence must be installed in order
- Final output (e.g., export_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing the specified output.
