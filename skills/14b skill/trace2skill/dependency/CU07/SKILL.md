---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Resource Conservation Strategy
Prioritize components required for final output. Monitor remaining work units and avoid unnecessary installations. Submit only when required_output is explicitly present in available_outputs and all dependencies are complete.

## Installation Order Flexibility
Independent components may be reordered but must respect prerequisites. Use starting_stock and required_output to determine optimal sequence. Never install a component without its prerequisites (check episode_completed_operations if uncertain).


## Critical Workflow Steps

1. **Verify Target Requirements First**: Confirm which components are strictly required for the target output (e.g., `font_ready`) before installing anything.
2. **Check Prerequisites**: Before installing a component, ensure all its dependencies are already met.
3. **Submit Immediately**: Use `submit_installation` as soon as the required output is achieved, without installing unrelated components.
4. **Avoid Unnecessary Installs**: Do not install components that are not explicitly required for the target output or its dependencies.

- **Verify prerequisites**: Use the `inspect` tool to confirm all dependencies are met before installing any component.
- **Install only required components**: Focus exclusively on components necessary for the target output (e.g., `install_glyph` for `glyph_ready`).
- **Submit immediately**: Once the required output is ready, use `submit_installation` to end the order and avoid unnecessary work unit consumption.
- **Check available outputs**: Before installing, use `inspect` to review `available_outputs` and `episode_completed_operations` to infer dependencies and avoid conflicts.


# Component upgrade skill

## Core Dependency Chain
All installations require this base sequence: Runtime → Glyph → Font → Text → Layout. Confirm each component's output in available_outputs before proceeding.

### Component-Specific Sequences
- **Screen**: Continue with Screen after Layout
- **Preview**: Continue with Glyph → Font → Text → Layout → Screen → Preview
- **Raster**: Continue with Layout → Raster
- **Print**: Continue with Layout → Raster → Print
- **PDF/Export**: Extend core sequence to Runtime → Glyph → Font → Text → Layout → Raster → PDF → Export

### Minimal Requirements
- `glyph_ready`: Runtime → Glyph
- `pdf_ready`: Full core sequence + Raster

## Installation Guidelines

## Installation Guidelines
### Prerequisite Validation
Before installing any component:
1. Confirm it is required for the target output
2. Check if all dependencies are already present in available_outputs
3. Avoid installing components with unmet prerequisites

### Target Focus
Only install components that directly contribute to the required_output. Discard optional components like Print when text_ready is the sole target.

### Resource Optimization Checklist
- [ ] Confirm required_output matches target
- [ ] Validate available_outputs against dependency tree
- [ ] Skip components not explicitly required for target
- [ ] Verify prerequisites are met before installation
- [ ] Use `inspect` after each major installation step

# Component upgrade skill

## Submission Protocol
### Immediate Submission Rule
Once all required outputs are ready (e.g., text_ready), execute `submit_installation` immediately. Do not proceed with additional installations after target achievement.

### Validation Steps
1. Verify target output (e.g., screen_ready, print_ready) appears in available_outputs via inspect
2. Ensure work_units > 0 before calling submit_installation
3. Confirm no missing prerequisites in episode_completed_operations