# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation with minimal calls while respecting dependencies and avoiding irreversible failures.

## Possible Strategies
1. **Dependency Validation**: Use the `inspect` tool to confirm current available outputs and identify missing prerequisites for Export and Print.
2. **Install Prerequisites in Order**: Install components in a sequence that satisfies dependencies (e.g., Runtime → Glyph → Font → Text → Layout → PDF → Export for Export, and Runtime → Print for Print).
3. **Minimize Calls**: Reuse components that are prerequisites for both targets (e.g., Runtime) and avoid redundant installations.
4. **Submit Immediately**: Call `submit_installation` once both export_ready and print_ready are confirmed.

## Retrieved Lessons
- **Component Installation Dependency Validation and Ordering**: Always validate dependencies before installing components to avoid voiding the image. Install prerequisites first (e.g., Runtime for Export and Print).
- **Export Sequence**: Export requires a sequence of components (Runtime → Glyph → Font → Text → Layout → PDF) before it can be installed successfully.
- **Print Dependencies**: Print can be installed directly if Runtime is already present, but its exact dependencies are not fully documented.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm no components are already ready.
2. **Install Runtime** (if not already present in starting_stock) as a prerequisite for both Export and Print.
3. **Install Glyph, Font, Text, Layout, and PDF** in sequence to satisfy Export's dependencies.
4. **Install Export** after all prerequisites are met.
5. **Install Print** directly if Runtime is already installed.
6. **Submit** using `submit_installation` once both export_ready and print_ready are confirmed in `available_outputs`.

## Cautions
- **Missing Prerequisites**: Installing a component without its required prerequisites (e.g., Export without Layout) will void the image and end the order.
- **Resource Constraints**: Each installation consumes one work unit and one call. Ensure sufficient work units are available before proceeding.
- **Unconfirmed Dependencies**: Some dependencies (e.g., Print's exact requirements) are not fully documented. Validate assumptions through inspection or testing.
- **Avoid Redundancy**: Do not reinstall components already present in `starting_stock` or `available_outputs`.

Current observations and environment feedback always override this skill.