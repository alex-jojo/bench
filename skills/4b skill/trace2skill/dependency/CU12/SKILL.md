# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: install_runtime → install_glyph → install_font → install_text → install_raster → install_screen → install_preview. Always inspect available_outputs after each installation. Confirm work units remain ≥1 before proceeding. Submit only when all requested outputs (e.g., runtime_ready, preview_ready) are confirmed in available_outputs.

### Prerequisite Check
Before installing any component, confirm all dependencies are present in available_outputs. Installing with missing prerequisites voids the image and ends the order.

### Validation Check
1. Inspect available_outputs to confirm required_output is ready
2. If required_output is ready, submit_installation immediately
3. Do not install components not specified in the target

### Dependency Sequences
- Follow [workflow-patterns.md](references/workflow-patterns.md) for dependency sequences (e.g., Preview requires `layout_ready` and `runtime_ready`)
- Always install components in an order that satisfies dependencies
- Use `inspect` to verify prerequisites before installation

### Key Workflow
1. Inspect available_outputs to confirm all prerequisites are present
2. Verify all dependencies are met before installation
3. Install components in dependency-respecting order
4. Submit when all requested outputs are ready

> [REQUIRED_OUTPUT_WORKFLOW](references/required_output_workflow.md) for detailed steps


## File references/required_output_workflow.md

# Required Output Workflow

## Key Steps
1. Always verify prerequisites before installation
2. Install only components explicitly required for the target output
3. Submit immediately when the required output is ready

## Common Pitfalls
- Installing unnecessary components (e.g., Preview when Layout is required)
- Skipping prerequisite checks
- Continuing installations after required output is achieved

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Component installation dependency sequences
---

# Component Installation Workflow Patterns

## Dependency Sequence 1: Preview Requirements
1. Install `layout_ready` first
2. Ensure `runtime_ready` is available
3. Install `preview_ready` last

## Dependency Sequence 2: Text Processing
1. Install `font_ready`
2. Install `text_ready`
3. Install `layout_ready`

## General Principle
Always install components in an order that satisfies dependencies for later steps. Use `inspect` to verify prerequisites before installation.

