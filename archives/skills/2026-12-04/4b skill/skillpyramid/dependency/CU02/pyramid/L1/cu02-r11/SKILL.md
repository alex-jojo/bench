---
name: dependency-cu02-cu02-r11
description: |
  **Provisional Skill:** Delegates structured component installation sequence with dependency constraints to achieve preview_ready
---

# Provisional Skill: Dependency Sequence with Constraints

## Purpose
Delegates structured component installation sequence with explicit prerequisite dependencies to achieve preview_ready

## When to Use
When a work order requires installing components in a dependency-ordered sequence to achieve preview_ready

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (preview_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: required_output is preview_ready | provides: structured dependency chain]

## Verification
- preview_ready must be present in available_outputs
- All components in the sequence must be installed in order
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing preview_ready
