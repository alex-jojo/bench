# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed components, minimizing calls and work units used.

## Possible Strategies
Install required components in sequence, then submit when both are ready. Reuse existing outputs where possible. Verify no hidden dependencies exist between components.

## Retrieved Lessons
- **component-installation-with-dependency-chain**: General pattern for component installation sequences, emphasizing prerequisite verification and resource efficiency.
- **dependency-cu01-cu01-r01**: Suggests Export may have complex dependencies, but this task's required_output focuses only on Export and Print.
- **dependency-cu01-cu01-r14**: Indicates Print installation may require no prerequisites beyond its own installation.

## Execution Checklist
1. **Inspect** the work image to confirm no outputs are already ready (as per starting_stock).
2. **Install Export** component using `install_export` (costs 1 call and 1 work unit).
3. **Install Print** component using `install_print` (costs 1 call and 1 work unit).
4. **Inspect** again to confirm both `export_ready` and `print_ready` are in available_outputs.
5. **Submit** using `submit_installation` when both outputs are confirmed (costs 0 calls).

## Cautions
- Avoid installing components that are already ready (risking image void).
- Verify no hidden dependencies exist between Export and Print (e.g., Export might require Runtime, Glyph, etc., which are not mentioned in this task).
- Ensure sufficient work units remain for installations (current resources: 11 work units, 13 remaining calls).

Current observations and environment feedback always override this skill.