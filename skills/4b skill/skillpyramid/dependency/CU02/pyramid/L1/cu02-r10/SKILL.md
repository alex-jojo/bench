---
name: dependency-cu02-cu02-r10
description: |
  **Provisional Skill:**
---

The installation of `pdf_ready` requires prerequisites not explicitly listed in the available outputs, leading to failure when attempted directly. This skill now delegates to a shared installation sequence skill for dependency ordering.

# Provisional Skill

## Purpose
A task that installs `pdf_ready` by delegating to a shared installation sequence skill that handles dependency ordering constraints.

## When to Use
When `pdf_ready` installation fails due to missing prerequisites and a structured dependency sequence is required.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Available outputs from previous installations
- The shared installation sequence skill for dependency ordering

## Workflow
1. [reuse skill: installation-sequence-with-dependency-constraints | when: installing pdf_ready | provides: dependency-ordered installation]
2. Verify `pdf_ready` is present in available_outputs

## Verification
- `pdf_ready` must be present in available_outputs
- All prerequisite components for `pdf_ready` must be installed in order

## Constraints / Guardrails
- Cannot install `pdf_ready` without completing the full dependency sequence
- Reuse of the shared skill enforces correct installation order
- Single-use installation prevents irreversible image voiding

## Output
Successful installation of `pdf_ready` via dependency-ordered sequence, with all required components installed in correct order.
