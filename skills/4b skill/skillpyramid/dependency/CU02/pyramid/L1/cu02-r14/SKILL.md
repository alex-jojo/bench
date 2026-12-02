---
name: dependency-cu02-cu02-r14
description: |
  **Provisional Skill:**
---

To achieve `print_ready`, the `install_print` component must be installed, as it is the only tool producing `print_ready`. This skill delegates to a shared installation sequence with dependency constraints to ensure proper component ordering.

# Provisional Skill

## Purpose
A specialized workflow to achieve `print_ready` by leveraging a shared installation sequence with dependency constraints.

## When to Use
When `print_ready` is required and the installation sequence must follow dependency constraints.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output: `print_ready`
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: achieving print_ready | provides: dependency-ordered installation]

## Verification
- `print_ready` must be present in available_outputs
- No component installed without its prerequisite
- Single-use installation prevents irreversible image voiding

## Constraints / Guardrails
- Cannot install `install_print` without `runtime_ready`
- Cannot install `print_ready` without `install_print`
- Submit only when `print_ready` is achieved

## Output
A completed installation sequence producing `print_ready` with proper dependency ordering.
