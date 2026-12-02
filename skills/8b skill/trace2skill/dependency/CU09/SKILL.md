# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock and required_output before installation. Install components in dependency order: Runtime → Glyph → Font → Layout → Text → Raster → Preview → Export. Confirm all outputs (e.g., runtime_ready, glyph_ready) are available before submission. Use inspect to validate available_outputs match expected dependencies. Never install without verifying prerequisites. Submit only when exact required outputs (e.g., pdf_ready) are confirmed ready.


## New Section

## Critical Workflow Steps
1. **Dependency Installation**: Install components in sequential order (Runtime → Glyph → Font → Layout → Text → Raster → Preview → Export) to satisfy hidden dependencies.
2. **Resource Management**: Install incrementally to preserve work units for critical steps.
3. **State Verification**: Use `inspect` to confirm outputs (e.g., runtime_ready) exist before proceeding.
4. **Minimal Submission**: Submit only when all requested outputs (e.g., pdf_ready) are explicitly confirmed ready.

## Dependency Installation Pattern
1. Check starting_stock against required_output
2. Install prerequisites in dependency order (Runtime → Glyph → Font → Layout → Text → Raster → Preview → Export)
3. Validate each installation produces expected output (e.g., glyph_ready)
4. Submit when all requested outputs are confirmed ready

*Use this pattern to avoid irreversible installation errors*
## Dependency Validation and Installation Prioritization
1. Always use `inspect` first to verify available_outputs and prerequisite relationships for target components.
2. Before installing any component:
   - Confirm all prerequisites are in `available_outputs`
   - Prioritize components directly required for `required_output`
   - Avoid non-essential installations (e.g., font/glyph/text unless explicitly needed)
3. If dependencies are missing, do not proceed - this voids the image irreversibly.
4. Regularly check `available_outputs` and `episode_completed_operations` to track progress

## Critical Workflow Checks
- **Verify component necessity**: Confirm each installation aligns with the required output (e.g., text_ready) before proceeding.
- **Submit immediately**: Achieve the required output and submit the work order without additional installations.

See [references/workflow-patterns.md](references/workflow-patterns.md) for critical dependency checks and submission triggers. See [references/dependency-checks.md](references/dependency-checks.md) for detailed dependency matrices and installation order examples.


## File references/dependency-checks.md

## Dependency Check Patterns

### PDF Component Requirements
- Must have text_ready, layout_ready, and font_ready installed before installation.

### General Rules
- Always inspect available_outputs before installation
- Prioritize components needed for the final output
- Use the starting_stock as a baseline for required components

## File references/workflow-patterns.md

## Dependency Check Workflow
1. Inspect starting_stock and target outputs
2. Confirm required_output is in the installation plan
3. Only install components needed for required_output
4. Submit when required_output is ready

## Submission Trigger
After installing the required_output, use submit_installation immediately. Do not install additional components after submission.

