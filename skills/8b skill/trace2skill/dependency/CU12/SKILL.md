# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Read [workflow-patterns.md](references/workflow-patterns.md) for detailed installation order validation and submission requirements.
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting stock explicitly: the image begins with no ready components. Follow the installation sequence: runtime → glyph → font → text → raster → screen → preview. Confirm each installation produces a new output in available_outputs. Monitor work units (minimum 5 remaining) and call counts (maximum 7). Submit only when preview_ready is present and all requested outputs are verified. Always inspect available_outputs before installation. Use the inspect tool to confirm dependencies and ensure prerequisites are met. Never install components that are already present in starting_stock or require missing prerequisites.


## New Section

## Critical workflow patterns
1. Always inspect available_outputs before installation
2. Install components in this order: runtime, glyph, font, text, raster, screen, preview
3. Never install components outside this sequence
4. Submit_installation only when all requested outputs are present in available_outputs

### Dependency Verification
- Pre-installation check: Use `inspect` to confirm all prerequisites are available in `available_outputs`
- Iterative inspection: After each installation, run `inspect` to update available outputs and validate next steps
- Required output check: Always verify if `required_output` is achieved before proceeding
- Prerequisite validation: Confirm dependencies for components being installed
- Early Termination: If required_output is achieved, submit immediately - no further installations are needed

### Critical Warning
Installing a component without its prerequisites permanently voids the image. Use inspect tool after every installation to maintain situational awareness.

## File references/workflow-patterns.md

## Installation Order Validation
- Start with install_runtime (mandatory first step)
- Proceed to install_glyph, install_font, install_text in sequence
- Ensure install_raster completes before install_screen and preview
- Never install components outside this sequence

## Submission Requirements
- Confirm all requested outputs are in available_outputs
- Check remaining work units are sufficient for final submission
- Do not submit until all dependencies are met

