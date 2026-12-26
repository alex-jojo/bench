---
name: component-installation-sequence-management
description: |
  Manage component installation sequences with prerequisite validation to avoid image voiding
---

# Component Installation Sequence Management

## Purpose
Validate and execute component installation sequences with dependency checks to ensure all prerequisites are met before installation

## When to Use
When installing components that require specific installation order or prerequisite components to be present

## Inputs / Expected Context
- Starting stock with pre-existing components (e.g., runtime_ready)
- Available_outputs list showing current state
- Required_output target (e.g., export_ready, font_ready)
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: before installation | provides: available_outputs]
2. Check required_output dependencies using episode_completed_operations
3. Install components in validated sequence, ensuring all prerequisites are present in available_outputs
4. [reuse skill: dependency-cu07-cu07-r01 | when: after prerequisite validation | provides: export_ready]
5. Repeat until required_output is in available_outputs
6. [reuse skill: submit_installation | when: all required outputs ready | provides: task completion]

## Verification
Confirm required_output is in available_outputs and no image voiding occurred during installation sequence

## Constraints / Guardrails
- Cannot install components with unmet prerequisites
- Cannot reinstall components already in available_outputs
- Must submit only when all required outputs are confirmed
- Work units must be sufficient for installation sequence

## Output
Validated component installation sequence with all prerequisites satisfied and required_output achieved
