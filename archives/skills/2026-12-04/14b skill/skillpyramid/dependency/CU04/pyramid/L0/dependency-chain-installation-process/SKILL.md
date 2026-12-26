---
name: dependency-chain-installation-process
description: |
  Core atomic capability for managing component installation sequences with prerequisite validation and submission logic
---

# Dependency Chain Installation Process

## Purpose
Validate prerequisites and sequence component installations to achieve required outputs without irreversible failures, reusing completed outputs and submitting only when all dependencies are satisfied.

## When to Use
- When installing components with potential dependencies (e.g., export_ready, font_ready, layout_ready)
- Before attempting installation of any component requiring prerequisite validation
- When managing sequential installation workflows with resource constraints

## Inputs / Expected Context
- Starting_stock with initial outputs (e.g., runtime_ready)
- Available_outputs list from the work image
- Required_output(s) to achieve (e.g., export_ready, font_ready)

## Workflow
1. Use `inspect` to verify available_outputs and remaining resources
2. Install components in sequence satisfying prerequisites (e.g., install_runtime → install_glyph → install_font → ...)
3. Reuse completed outputs to avoid redundant installations
4. Submit via `submit_installation` only when all required outputs are confirmed ready
[reuse skill: dependency-chain-installation-process | when: managing installation sequences | provides: prerequisite validation and submission logic]

## Verification
- Confirm `episode_completed_operations` includes all necessary installations in valid order
- Ensure `submit_installation` is called only when required outputs are explicitly available
- Validate no components were installed with unmet prerequisites

## Constraints / Guardrails
- Never install a component with unmet prerequisites (risking image void)
- Submit only when all required outputs are confirmed ready
- Avoid installing components that are already ready (wastes work units)
- Follow supplier rules: "installing with a missing prerequisite" permanently voids the image

## Output
- Valid work image with all required outputs ready for submission
- No irreversible failures during installation sequence
- Explicit confirmation of prerequisite validation through the shared process
