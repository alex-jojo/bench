# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer component dependency chains from work-order histories. Install prerequisites first, verify required outputs in available_outputs before submission, and only install components directly needed for the target output.


## Core Strategies
1. **Dependency Chain**: Install foundational components in sequence (Runtime → Glyph → Font → Text → Layout → Screen/Preview/Raster) before higher-level components.
2. **Output Verification**: Confirm each component's output (e.g., `runtime_ready`) is in available_outputs after installation.
3. **Target Focus**: Prioritize only components directly contributing to required_output to conserve work units.
4. **Timely Submission**: Submit only when all required_output components are explicitly in available_outputs.


## Installation Sequence

Follow this dependency order as a baseline:
- Runtime (runtime_ready)
- Glyph (glyph_ready)
- Font (font_ready)
- Text (text_ready)
- Layout (layout_ready)
- Screen (screen_ready)/Preview (preview_ready)/Raster (raster_ready)
Adjust based on task requirements but maintain causal dependencies.

## Verification Process

After each installation:
1. Use `inspect` to confirm the produced output appears in available_outputs
2. Check for unmet prerequisites or conflicting states
3. Avoid reinstalling components already marked as ready

## Submission Protocol

Only call submit_installation when:
- All required_output components are explicitly in available_outputs
- No pending prerequisites remain unmet
- The work order meets exact output specifications

## Resource Optimization

Install only components directly contributing to required_output. Reuse already installed outputs to avoid redundant work unit consumption. Avoid installing unnecessary components like Print or Export unless explicitly required.


*Reference: [Dependency Check Patterns](references/dependency-checks.md) for detailed prerequisite validation workflows.

## File references/dependency-checks.md

---
name: dependency-checks
description: Component dependency hierarchy and validation workflows.
---

# Dependency Check Patterns

## Prerequisite Validation Workflow
1. **Inspect first**: Run `inspect` to identify required prerequisites for your target output (e.g., `print_ready`).
2. **Map dependencies**: Cross-reference available outputs with the component's requirements.
3. **Install sequentially**: Address missing dependencies before installing the target component.
4. **Confirm completion**: Use `inspect` again to verify all prerequisites are satisfied before proceeding.

## Example: Print Component Requirements
- Required: `layout_ready` and `raster_ready`
- Optional: `font_ready` (if text rendering is needed)

## Component Dependency Checklist
- **Runtime** (required by all components)
- **Glyph** → **Font** → **Text** → **Layout**
- **Layout** → **PDF**, **Preview**, **Screen**, **Raster**
- **PDF** → **Export**

## Warning
Never assume dependencies are met. Always validate with `inspect` to avoid irreversible failures.

