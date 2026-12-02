# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

See [references/dependency-checklist.md](references/dependency-checklist.md) for core installation order and validation rules. See [references/workflow-patterns.md](references/workflow-patterns.md) for dependency installation examples and verification patterns.


## Critical Workflow
1. Use `inspect` to identify starting_stock and required_output dependencies
2. Verify all prerequisites for each component using `inspect` before installation
3. Prioritize components directly required for the target output
4. Install only missing components in dependency order
5. Regularly inspect progress before critical installations
6. Submit only when all requested outputs are ready

## Critical Workflow Steps
1. Always inspect available_outputs before installing components
2. Verify prerequisites (e.g., layout_ready, text_ready) for PDF installation
3. Check dependencies explicitly - no assumptions about component interchangeability
4. Validate progress after each installation using the inspect tool

### Prerequisite Validation
Always check if a component's prerequisites are met before installation. Use `inspect` to verify available_outputs and remaining resources.

### Target Alignment
Install only components that directly contribute to the required_output. Avoid installing non-essential components like raster, font, or preview when glyph_ready is sufficient.


## Learning objective

### Component Prioritization
Focus on components required for the target output (e.g., `print_ready`). Skip components not explicitly needed (e.g., `glyph_ready`, `raster_ready`). Use `inspect` to identify missing components and adjust installation order accordingly.

### Minimal Action Optimization
Use exactly 4 installation tools + 1 submit: identify only required outputs (e.g., `raster_ready`, `preview_ready`) and install corresponding components. Avoid exploring irrelevant tools.

### State Validation
Always inspect available_outputs after each installation. Confirm all requested outputs are explicitly present before submitting. Submission fails if any output is missing or dependencies are incomplete.

## File references/dependency-checklist.md

## Component Dependency Checklist

### Core Installation Order
1. **Text** → 2. **Font** → 3. **Layout** → 4. **Export

### Optional Components
- **Raster** (for image processing)
- **Preview** (for visual verification)
- **Print** (for output formatting)

### Validation Rules
- Always inspect available_outputs before installation
- Never install components without verified prerequisites
- Submit only when all required outputs are present in available_outputs

## File references/workflow-patterns.md

## Dependency Installation Patterns

### Minimal Installation
1. Start with `inspect` to identify starting_stock and target outputs
2. Cross-reference required_output with available_outputs
3. Install components in prerequisite order
4. Verify each installation produces expected outputs
5. Submit only when all required outputs are ready

### Example:
If target is `glyph_ready`:
- Check if `glyph_ready` is already in starting_stock
- If not, install `install_glyph` only
- Do not install unrelated components like `raster` or `preview`

## Dependency Verification Pattern
Before installing any component:
1. Use `inspect` to confirm all required outputs are in available_outputs
2. Cross-check component dependencies against the target outputs
3. Only install when all prerequisites (e.g., layout_ready, text_ready) are confirmed

## Inspection Checklist
- After each installation, verify:
  - All required outputs are present
  - No missing prerequisites for next steps
  - No duplicate installations

