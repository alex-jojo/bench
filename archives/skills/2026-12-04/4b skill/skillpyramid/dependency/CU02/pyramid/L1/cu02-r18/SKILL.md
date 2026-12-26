---
name: dependency-cu02-cu02-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
Uses a structured dependency sequence to install components in the correct order, ensuring prerequisites are met before installing `screen_ready`.

# Provisional Skill: Dependency-Ordered Installation

## Purpose
A reusable pattern for installing components in a dependency-ordered sequence to achieve specific outputs, including `screen_ready`.

## When to Use
When a work order requires installing multiple components in a specific order with explicit prerequisite dependencies, particularly for `screen_ready`.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (e.g., screen_ready)
- Available outputs from previous installations

## Workflow
1. [reuse skill: installation-sequence-with-dependency-constraints | when: installing components in dependency order | provides: structured installation sequence]
2. Install screen_ready after all prerequisites are satisfied.

## Verification
- All components in the sequence must be installed in order
- `screen_ready` must be installed only after all prerequisites are met
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing the specified output including `screen_ready`.
