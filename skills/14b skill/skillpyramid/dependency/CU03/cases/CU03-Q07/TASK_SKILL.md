# Export and Print Installation Minimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with minimal resource consumption while adhering to single-use installation constraints

## Possible Strategies
1. Verify initial state using inspect
2. Install Export component if not already ready
3. Install Print component if not already ready
4. Confirm both required outputs are ready
5. Submit completed work order

## Retrieved Lessons
- component-installation-prerequisite-sequence: Ensures proper installation order when dependencies exist
- sequential-component-installation-pattern: Optimizes installation sequence to minimize calls
- dependency-cu03-cu03-r14: Prevents invalid installations that would void the image

## Execution Checklist
1. Use inspect to verify initial state (no components ready)
2. Execute install_export if export_ready not present
3. Execute install_print if print_ready not present
4. Confirm both export_ready and print_ready are in available_outputs
5. Execute submit_installation when both required outputs are ready

## Cautions
- Never install a component that is already ready (voids image)
- Each installation consumes one work unit and one call
- Submit only when both required outputs are confirmed ready
- Avoid installing components with missing prerequisites (inspect first)
- Do not install components unrelated to required_output (export_ready and print_ready)

Current observations and environment feedback always override this skill.