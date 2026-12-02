# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

- **Always inspect** available_outputs and starting_stock before installation
- **Verify prerequisites** for each component (e.g., print_ready for export)
- **Focus on target outputs** first, avoiding unrelated components (e.g., Glyph/Font/Text for Preview)
- **Install only required components** for target outputs; avoid extra installations
- **Track dependencies systematically** (e.g., layout_ready → pdf_ready, Runtime → Glyph → Font → Text → Layout)
- **Monitor work units** before each installation; prioritize components that free work units
- **Submit only when** all required outputs are explicitly available
- **Confirm task completion** before installing non-essential components
- **Validate prerequisites** using inspect tool
- **Stop installation** after achieving required outputs to avoid voiding the image
- **Use sequential installation** to conserve work units
- **Avoid installing components** that are already available

> ⚠️ Installing unnecessary components or proceeding without verifying output completion will permanently void the image. Always inspect available_outputs before acting.


## New Section

## Key Workflow Patterns
1. **Dependency Order**: Install Runtime, Glyph, Font, Text, and Raster before Print/Screen. 
2. **Output Tracking**: Verify available_outputs after each installation to confirm intermediate completions. 
3. **Precision Submission**: Submit immediately when all required outputs (e.g., screen_ready) are in available_outputs.

- [dependency-patterns](references/dependency-patterns.md)

- [workflow-patterns](references/workflow-patterns.md)

## File references/dependency-patterns.md

## Dependency Installation Patterns

### Critical Order
Install components with strict prerequisites first: Runtime → Glyph → Font → Text → Layout. Export/Preview should be prioritized early to conserve work units.

### Validation
Always inspect `available_outputs` and `starting_stock` before installation. Use `inspect` tool to verify prerequisites are met before installing target components.

## File references/workflow-patterns.md

## Dependency Installation Patterns

### Prerequisite First
Install components with dependencies (e.g., export_ready requires preview_ready) before their dependents.

### Sequential Installation
Install one component at a time to preserve work units for critical steps.

### Target Focus
Only install components directly needed for the required_output, avoiding unnecessary installations.

