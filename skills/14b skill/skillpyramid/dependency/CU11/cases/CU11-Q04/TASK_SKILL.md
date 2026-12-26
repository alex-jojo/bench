# Print Installation Workstation Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisites for delivering a workstation with Print ready

## Possible Strategies
Verify existing components, install missing Print component using available tools, submit when all requirements are satisfied

## Retrieved Lessons
- component-installation-prerequisite-management: Emphasizes dependency-aware sequencing and prerequisite validation
- dependency-cu11-cu11-r20: Highlights text installation dependencies and workstation delivery requirements
- system-component-installation-framework: Provides pattern for managing component installation workflows with submission-only-on-complete logic

## Execution Checklist
1. **Inspect** current available_outputs to confirm print_ready status and resource availability
2. If print_ready is missing, install it using install_print tool
3. Verify all prerequisites are satisfied through inspection
4. Submit completed workstation using submit_installation when print_ready is confirmed

## Cautions
- Avoid installing Print if prerequisite components are missing (validate through inspection)
- Ensure no conflicting installations are attempted
- Verify resource availability (work units) before installation
- Submit only when print_ready is explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.