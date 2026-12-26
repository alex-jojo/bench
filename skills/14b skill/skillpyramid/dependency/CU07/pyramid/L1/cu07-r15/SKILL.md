---
name: dependency-cu07-cu07-r15
description: |
  Install Raster component using validated sequence management for dependencies
---

# Raster Installation with Sequence Management

## Purpose
Achieve `raster_ready` by delegating to component-installation-sequence-management for prerequisite validation and execution

## When to Use
When installing Raster component requiring specific prerequisite components in sequence

## Inputs / Expected Context
- Empty starting stock (all components must be installed)
- Available_outputs list showing current state
- Required_output target: `raster_ready`
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: before installation | provides: validated installation sequence]
2. [reuse skill: submit_installation | when: raster_ready confirmed | provides: task completion]

## Verification
Confirm `raster_ready` is in available_outputs and no image voiding occurred during sequence execution

## Constraints / Guardrails
- Must use validated sequence from shared management skill
- Cannot bypass prerequisite validation
- Must submit only when `raster_ready` is confirmed
- Work units must be sufficient for full sequence

## Output
`raster_ready` achieved through validated dependency sequence management
