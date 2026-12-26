---
name: validate-and-install-dependency-chain
description: |
  Validate prerequisite components and install them in sequence to enable target installation.
---

# Validate and Install Dependency Chain

## Purpose
Identify and sequentially install required prerequisite components for a target installation, ensuring all dependencies are met before proceeding.

## When to Use
When installing a component that requires specific prerequisites to be installed first, as inferred from observed dependency chains in component installation trajectories.

## Inputs / Expected Context
- Target component to install (e.g., `export_ready`, `font_ready`, etc.)
- Current `available_outputs` from the work image
- `starting_stock` containing pre-installed components

## Workflow
[reuse skill: validate-and-install-dependency-chain | when: prerequisite validation needed | provides: sequential dependency installation]

## Verification
- Confirm all prerequisite components are present in `available_outputs` before installing the target.
- Ensure no intermediate steps trigger "missing_processing_prerequisite" errors.
- Validate submission occurs only after the target component is explicitly ready.

## Constraints / Guardrails
- Do not install components out of observed dependency order (e.g., installing `font_ready` before `runtime_ready`).
- Avoid redundant installations of already-present components.
- Submit immediately after achieving the target component to prevent unnecessary actions.

## Output
A work image where the target component is installed with all required prerequisites validated and sequentially installed.
