# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## References
- [Dependency Rules](references/dependency-rules.md): Detailed rules for component independence and installation order.



## New Section

## Workflow Validation Checkpoints

1. **Verify prerequisites first**: Use `inspect` to confirm available_outputs and required dependencies before installing any component.
2. **Submit immediately**: When required_output is present in available_outputs, use `submit_installation` without additional installations.
3. **Avoid redundant work**: Only install components explicitly required for the task or its dependencies.

> Example: If `text_ready` is achieved, submit immediately rather than installing `screen_ready` which may introduce unmet dependencies.


## Submission Protocol
- Only call `submit_installation` when required_output appears in available_outputs
- Confirm with `inspect` before submission
- Avoid installing new components after submission to prevent image voiding

## Optimization Rules
- Minimize installation steps by installing only missing components
- Avoid redundant installations (e.g., Export/PDF unless required)
- Prioritize resource conservation to maintain work unit availability
## Prerequisite Verification
1. **Inspect first**: Always use the `inspect` tool to verify dependencies for target components before installation.
2. **Check prerequisites**: Confirm required outputs (e.g., `layout_ready`, `raster_ready`) are available before installing components like `preview_ready`.
3. **Prioritize critical path**: Focus on components directly required for the target output, avoiding unrelated installations like `glyph_ready` or `text_ready` unless explicitly needed.

## Core Installation Sequence
Install components in this foundational order: Runtime → Glyph → Font. After Font, proceed with target-specific dependencies:
- For `raster_ready`: Text → Raster
- For `screen_ready`: Layout → Screen
- For `print_ready`: Text → Raster → Print
- For `export_ready`: Runtime → Glyph → Font → Text → Raster → PDF → Export
Verify each step with `inspect` to confirm output availability in available_outputs.

## Dependency Validation Workflow
1. Use `inspect` to confirm prerequisites for each component before installation
2. Check `episode_completed_operations` to infer required dependencies for target outputs
3. Validate explicit dependency chains: PDF → layout → raster → font → glyph
4. Never install a component without first validating its prerequisites through inspection


## File references/dependency-rules.md

---
name: dependency-rules
description: Rules for component independence and installation order
---

# Component Dependency Rules

## Core Principles
- **Independent installations**: Each component (e.g., `install_raster`) produces its own output (`raster_ready`) and does not depend on other components unless explicitly stated in tool definitions.
- **Single-target focus**: Only install components that directly contribute to the `required_output` specified in the task.
- **Prerequisite validation**: Use the `inspect` tool before installing to confirm no missing prerequisites for the target component.

## Example Workflow
1. Use `inspect` to check if `raster_ready` is already in `available_outputs`.
2. If not, directly install `install_raster` (no intermediate steps required).
3. Avoid installing `install_pdf`, `install_layout`, etc., unless they are explicitly required by the task.
4. Submit only after `raster_ready` is confirmed.

