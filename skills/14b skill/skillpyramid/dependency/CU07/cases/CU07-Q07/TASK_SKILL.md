# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with prerequisite validation to ensure both are ready for use while minimizing calls and avoiding image voiding.

## Possible Strategies
1. Validate current state using inspect
2. Install Export component if missing
3. Install Print component if missing
4. Submit when both required outputs are ready

## Retrieved Lessons
- Use component-installation-sequence-management to validate installation order and prevent image voiding
- Follow print installation sequence validation from dependency-cu07-cu07-r13
- Reference export installation order management from dependency-cu07-cu07-r01

## Execution Checklist
1. [inspect] Confirm no existing export_ready or print_ready outputs in available_outputs
2. If export_ready is missing, [install_export] to produce it
3. If print_ready is missing, [install_print] to produce it
4. Verify both export_ready and print_ready are in available_outputs
5. [submit_installation] to complete the work order

## Cautions
- Installing components with unmet prerequisites may void the image
- Must verify component readiness before installation
- Work units are limited (11 available) but only 2 installations needed
- Cannot reinstall components already marked as ready
- Always confirm required_output is achieved before submission

Current observations and environment feedback always override this skill.