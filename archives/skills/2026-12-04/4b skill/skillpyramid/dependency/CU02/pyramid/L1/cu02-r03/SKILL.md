---
name: dependency-cu02-cu02-r03
description: |
  **Provisional Skill:**
---

A skill that delegates to a structured installation sequence with dependency constraints to achieve font_ready.

# Provisional Skill

## Purpose
A skill that uses a reusable installation sequence to achieve font_ready by following dependency constraints.

## When to Use
When a work order requires installing components in a specific order with explicit prerequisite dependencies to achieve font_ready.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (font_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: font_ready | provides: font_ready]

## Verification
- font_ready must be present in available_outputs
- All components in the sequence must be installed in order
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with components installed in dependency order, producing font_ready.
