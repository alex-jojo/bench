# Preview and Print Verification Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify component readiness for a workstation delivery task where required outputs are already present in starting_stock

## Possible Strategies
Confirm existing readiness through inspection, then submit without unnecessary installations

## Retrieved Lessons
- component-installation-hierarchical-dependency-workflow: Emphasizes avoiding image voiding through proper verification
- dependency-cu08-cu08-r04: Highlights importance of checking existing readiness before installations
- component-installation-prerequisite-dependencies: Suggests verification sequence before any installation attempts

## Execution Checklist
1. Use inspect tool to confirm availability of preview_ready and print_ready in available_outputs
2. Verify that no installation tools (install_export, install_pdf, etc.) are needed for required_output
3. Execute submit_installation when both required outputs are confirmed ready
4. Avoid any installation attempts that would risk voiding the image

## Cautions
Installing components already present in starting_stock will permanently void the image. Must strictly verify existing outputs before any installation attempts. Submission should only occur when both required outputs are confirmed ready.

Current observations and environment feedback always override this skill.