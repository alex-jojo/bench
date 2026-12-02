---
name: dependency-cu02-cu02-r17
description: |
  **Provisional Skill:** Delegates structured component installation sequence to shared dependency management skill for achieving screen_ready.
---

# Provisional Skill

## Purpose
Leverages shared dependency management skill to achieve screen_ready through ordered component installation.

## When to Use
When screen_ready requires installing components in a dependency-ordered sequence with explicit prerequisite dependencies.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (screen_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: screen_ready | provides: dependency ordering]

## Verification
- All components in the sequence must be installed in order
- Final output (screen_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing screen_ready.
