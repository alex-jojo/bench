---
name: dependency-cu02-cu02-r13
description: |
  **Provisional Skill:**
---

To achieve `print_ready`, delegate to a structured component installation sequence with dependency constraints.

# Provisional Skill

## Purpose
Delegate to a standardized installation sequence that enforces dependency ordering for achieving `print_ready`.

## When to Use
When a work order requires installing components in a dependency-ordered sequence to achieve `print_ready`.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (`print_ready`)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: print_ready | provides: print_ready]

## Verification
- `print_ready` output is present in available_outputs
- All components in the sequence are installed in the correct order
- No component is installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with components installed in dependency order, producing `print_ready`.
