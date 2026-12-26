---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Workflow Steps
1. **Verify Prerequisites**: Use `inspect` to check `available_outputs` and `episode_completed_operations` before installing any component.
2. **Follow Required Output Order**: Install components in the sequence dictated by the `required_output` (e.g., install `layout_ready` before `export_ready` if dependent).
3. **Dependency Chain Validation**: For components with known dependencies (e.g., `pdf_ready` requires `layout_ready`), ensure prerequisite components are installed and available before proceeding.
4. **Minimal Installations**: Only install components explicitly needed for the required output. Avoid extra installations that may introduce conflicts.
5. **Submit When Ready**: Use `submit_installation` only when all requested outputs are in `available_outputs`.

### Prerequisite Check Example
Before installing `install_export`, run `inspect` to confirm `layout_ready` and `font_ready` are available in `available_outputs`.



### Dependency Validation
For critical components (e.g. print_ready): 
- Verify raster_ready, layout_ready, and font_ready are present
- Confirm text_ready is installed
- Follow dependency chains from required_output back to base components

### Workflow
1. Always inspect available_outputs before installing any component
2. Validate prerequisites through inspection
3. Reuse existing available_outputs to minimize installations
4. Install only components explicitly listed in required_output
5. Submit immediately when all required_output components are ready



### Validation Checks
- Check available_outputs before each installation
- Confirm required_output components are present before submission
- Do not install components not in required_output
- Use inspect to confirm component states before attempting installations



### Critical Warnings
DO NOT install components without verifying prerequisites are available. Use inspect tool to confirm each component's dependency is met before installation.
DO NOT install components out of order. DO NOT skip reusable outputs from starting_stock. Verify all required outputs are present in available_outputs before submitting.



## Installation Order
Install components in this sequence to meet dependencies:
1. Runtime
2. Glyph
3. Font
4. Text
5. Raster
6. Layout
7. Export
8. Preview
9. PDF
10. Print
11. Screen

Check all prerequisites before installing each component.
