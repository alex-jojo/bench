# Export and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies while minimizing resource usage. Target output: export_ready AND print_ready.

## Possible Strategies
1. Verify required outputs are missing using inspect
2. Install Export component using install_export
3. Install Print component using install_print
4. Submit completed workstation via submit_installation

## Retrieved Lessons
- component-installation-hierarchical-dependency-workflow: Provides framework for sequential component installation with dependency checks
- dependency-cu08-cu08-r02: Highlights Export's potential prerequisites already satisfied by starting_stock
- component-installation-prerequisite-dependencies: Emphasizes verifying dependencies before installation

## Execution Checklist
1. [Inspect] Confirm export_ready and print_ready are not already present in available_outputs
2. [Install Export] Execute install_export to produce export_ready (consumes 1 work unit, 1 call)
3. [Install Print] Execute install_print to produce print_ready (consumes 1 work unit, 1 call)
4. [Submit] Execute submit_installation when both export_ready and print_ready are confirmed in available_outputs

## Cautions
- Ensure no missing prerequisites for Export/Print installation (check starting_stock and available_outputs)
- Avoid redundant installations that would void the image (do not reinstall components already present)
- Submit only when both required outputs are explicitly ready (validate available_outputs before submission)

Current observations and environment feedback always override this skill.