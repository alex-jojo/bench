---
name: multi-select-mr10-r07
description: |
  Skill: Training with Presentation and Breakout Groups with Reused Lighting Setup
---

# Training with Presentation and Breakout Groups

## Purpose
Enables video conferencing terminal for training sessions requiring presentation and breakout groups, building on foundational lighting and occupancy setup.

## When to Use
- For training sessions (`training = true`) with presentation (`presentation = true`) and breakout groups (`breakout_groups = true`)
- After confirming foundational setup with [reuse skill: main-lighting-and-door-sign]

## Inputs / Expected Context
- Room booking request with `training = true`, `presentation = true`, and `breakout_groups = true`
- Confirmed availability of main lighting and door occupancy sign setup

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: training with presentation and breakout groups | provides: main lighting and door occupancy sign]
2. Enable video conferencing terminal (d) to support presentation and breakout group communication
3. Confirm readiness with final check

## Verification
- The shared lighting/sign skill is properly reused
- Video conferencing terminal (d) is enabled in the on-list
- No conditional exceptions based on attributes
- Required devices are enabled in the correct order

## Constraints / Guardrails
- Depends on the universal lighting/sign skill being available
- Video conferencing terminal (d) must be explicitly enabled for presentation needs
- Must be enabled before final readiness confirmation
- Cannot omit foundational setup steps

## Output
Confirmed room preparation with essential lighting and occupancy indication
