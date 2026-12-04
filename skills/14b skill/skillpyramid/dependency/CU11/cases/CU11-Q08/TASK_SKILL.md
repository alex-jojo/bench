# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with dependency validation for a workstation requiring export_ready and print_ready outputs

## Possible Strategies
Verify required outputs are missing, install only necessary components in optimal order, and submit when both export_ready and print_ready are achieved. Leverage existing components from starting_stock to minimize redundant installations.

## Retrieved Lessons
- **dependency-cu11-cu11-r08**: Confirm required outputs are not already present before installation. Use inspection to validate prerequisites for non-essential components.
- **component-installation-with-dependency-chain-validation**: Sequence installations with explicit prerequisite validation to avoid irreversible image voiding.
- **dependency-cu11-cu11-r17**: Ordered component delivery ensures successful installation chains (e.g., runtime → glyph → font → layout → screen).

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready and print_ready are not already present in starting_stock
2. **Install Export** component using install_export (consumes 1 work unit)
3. **Install Print** component using install_print (consumes 1 work unit)
4. **Submit** installation using submit_installation when both export_ready and print_ready are confirmed in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image. Verify all required outputs are not already present in starting_stock before installation.
- Submission requires both export_ready and print_ready to be complete. Avoid installing unrelated components that may introduce untested dependencies.
- If installation fails at any step, the image is voided and the order ends. Prioritize minimal calls by reusing existing components from starting_stock.

Current observations and environment feedback always override this skill.