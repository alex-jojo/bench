---
name: dependency-cu03-cu03-r04
description: |
  Font Installation with Reused Dependency Management
---

# Font Installation with Reused Dependency Management

## Purpose
Install font component with automated prerequisite validation through shared dependency management

## When to Use
When installing font component (requires runtime_ready) and needing to ensure no untested dependencies are introduced

## Inputs / Expected Context
Available outputs from starting_stock, episode_completed_operations, and required_output specifications

## Workflow
[reuse skill: prerequisite-dependency-management | when: installing font component | provides: validated dependency chain]
Verify font_ready is present in available_outputs after reuse execution

## Verification
Confirm font_ready is present without unmet dependencies or image voiding

## Constraints / Guardrails
- Only font_ready is required for this installation path
- Reuse reference handles all dependency validation
- Submit immediately after reuse execution completes

## Output
Valid work image with font_ready ready and no unmet dependencies
