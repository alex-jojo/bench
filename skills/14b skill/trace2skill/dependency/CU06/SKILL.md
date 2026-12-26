# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Initial State Verification
Always confirm the starting stock has no pre-installed components using `inspect` before beginning installations.

## Work Unit Management
Prioritize installations that consume work units efficiently. Leave sufficient remaining resources (e.g., 6/11 units) by avoiding redundant steps or unnecessary installations.

## Minimal Call Pattern
Use exactly 4 installation operations (Runtime, Glyph, Font, Screen) followed by 1 submission. This matches the optimal 5-call sequence proven in CU06-R17 and satisfies the 'fewest calls' requirement in common_instructions.


## Key Procedures
1. **Verify dependencies first**: Use the `inspect` tool to confirm all prerequisites for target components before installation.
2. **Install only required components**: Focus on components explicitly needed for the required_output, avoiding irrelevant installations.
3. **Check for missing prerequisites**: If a component installation fails due to missing dependencies, inspect the system state and address gaps before retrying.

## Critical Installation Rules
1. **Prerequisite Check**: Always use `inspect` to verify component dependencies before installation. For example, Print may require Layout or Raster, PDF requires Font/Glyph, and Screen requires Runtime.
2. **Output Focus**: Install only components directly required for the target output (e.g., `print_ready`). Avoid installing unrelated components like Glyph, Font, or Screen unless explicitly needed.
3. **Resource Planning**: Use `inspect` first to understand available outputs and work units. This prevents wasted calls and invalid installations.

## Workflow Checklist
1. **Verify Required Output**: Use `inspect` to confirm the exact target output (e.g., `raster_ready`) before any installations.
2. **Check Dependencies**: Use `inspect` to identify prerequisites for the target component.
3. **Install Only Required Components**: Execute installations strictly for the target component and its verified dependencies.
4. **Submit Immediately**: Once the required output is ready, use `submit_installation` without unnecessary steps.

## Submission Strategy
Always use `submit_installation` as soon as the required_output is ready. Installing extra components after target achievement risks irreversible failures from missing prerequisites.

See [references/dependency-check.md](references/dependency-check.md) for detailed dependency validation patterns.


## Learning objective

## Dependency Chains

### Preview Dependency Chain
Install foundational components (Runtime → Glyph → Font → Screen) before target outputs like Preview. Follow the observed order: Runtime → Glyph → Font → Screen → Preview.

### Print Dependency Chain
Install components in this order: Runtime → Glyph → Font → Text → Layout → Raster → Print. Each component is a prerequisite for the next in this sequence.

### Screen Dependency Chain
Install Runtime → Glyph → Font before Screen to achieve screen_ready. Verify runtime_ready, glyph_ready, and font_ready are present in available_outputs before installing Screen.

### Text Dependency Chain
Follow this sequence to ensure text readiness:
1. Install `runtime_ready`
2. Install `glyph_ready`
3. Install `font_ready`
4. Install `text_ready`

### Raster Dependency Chain
Install components in this sequence:
1. `install_runtime` (required foundation)
2. `install_glyph` (depends on Runtime)
3. `install_font` (depends on Glyph)
4. `install_text` (depends on Font)
5. `install_layout` (depends on Text)
6. `install_raster` (depends on Layout)

Verify each component's output is ready before proceeding.


## Resource Conservation Strategy
- Install only components needed for required_output (e.g., only Runtime and Glyph were needed for glyph_ready in CU06-R05)
- Reuse existing outputs in starting_stock
- Minimize calls by avoiding redundant installations (7 calls used 7 work units in CU06-R01)
- Check required_output against available_outputs before installing

## Submission Validation Rules
- Always use `inspect` to confirm all required outputs are in available_outputs
- Never submit with incomplete dependencies
- Submission consumes no work units but ends the order
- Confirm required_output is present and not transient before calling submit_installation

## Submission Protocols
- For Preview: Submit only after `preview_ready` is confirmed.
- For Print: Only submit after `print_ready` is present in available_outputs.
- For Screen: Submit only after `screen_ready` is available.
- For Text: Only call `submit_installation` after observing `text_ready` in available_outputs.
- For Raster: Submit only after `raster_ready` is confirmed.

## File references/dependency-check.md

---
name: dependency-check
description: Patterns for validating component dependencies before installation
---

# Dependency Validation Checklist

## Pre-Installation Verification Steps
1. Use `inspect` to read `available_outputs` and `remaining_resources`
2. Cross-reference required_output dependencies with `episode_completed_operations`
3. Confirm all prerequisites are present in `starting_stock` or already installed

## Example Workflow
```plaintext
inspect
if preview_ready not in available_outputs:
   if layout_ready not in available_outputs:
      install_layout
   if raster_ready not in available_outputs:
      install_raster
   install_preview
```

## Common Prerequisite Mappings
| Component     | Required Prerequisites       |
|---------------|------------------------------|
| preview       | layout, raster               |
| print         | font, text                   |
| pdf           | glyph, font                  |
| screen        | runtime                      |
```

