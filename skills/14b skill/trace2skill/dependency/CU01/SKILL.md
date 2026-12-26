---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer dependencies and required components from task descriptions. Use the inspect tool to validate prerequisites before installation. Focus on the minimal set of components needed for the target output. Follow structured sequences for core dependencies while allowing flexible reordering of independent components.


## Critical Workflow Rules

1. **Inspect first**: Always use `inspect` to verify available_outputs and episode_completed_operations before installing any component.
2. **Target focus**: Install only components required for the requested output (e.g., print_ready requires runtime_ready and raster_ready).
3. **Prerequisite validation**: Do not install components with unmet dependencies; use inspect to confirm prerequisites are met.
4. **Work unit conservation**: Avoid installing components that do not contribute to the target output to preserve work units.

## Installation Sequence Guidelines

- **Core sequence**: Install Runtime → Glyph first. Subsequent steps depend on the target output:
  - For Screen/Preview: Continue with Font → Text → Screen → Preview
  - For Raster: Add Raster after Glyph
  - For Print: Add Raster after Glyph and ensure Runtime/Glyph are installed
- **Independent components**: Components with no direct dependencies (e.g., Font, Text) may be installed in any order after Runtime is satisfied, provided prerequisites are met.

## Dependency Verification Process
1. Use `inspect` to confirm available_outputs and episode_completed_operations before installing any components.
2. Map required_output to its dependency chain (e.g., pdf_ready requires layout_ready and runtime_ready).
3. Install only components directly or indirectly required for the target output.
4. Validate prerequisites with `inspect` before critical installations to avoid irreversible failures.

## Resource Optimization Rules
- Avoid installing components not in the dependency path of required_output
- Confirm all prerequisites are met before installing target components
- Use `inspect` after each installation to validate progress toward required_output
- Reserve 1 work unit for final submission
- Check work units before installing using inspect

## Error Prevention Checklist

- [ ] Verify required_output matches installed components
- [ ] Confirm all prerequisites are present via inspect
- [ ] Skip components not listed in dependencies for the target
- [ ] Submit immediately when required_output is ready
- [ ] Cross-check starting_stock against required_output

## Submission Validation
1. Wait for required output (e.g., preview_ready, raster_ready, screen_ready) in available_outputs before submitting
2. Confirm all dependencies are installed (e.g., Runtime, Glyph, Font, Text for Screen; Runtime, Glyph, Raster for Print)
3. Submit immediately after final required output appears to minimize calls


## Starting Stock Verification
- Always cross-check initial starting_stock against required_output.
- When no components are pre-installed and export_ready is required, initiate the full dependency chain from Runtime.
