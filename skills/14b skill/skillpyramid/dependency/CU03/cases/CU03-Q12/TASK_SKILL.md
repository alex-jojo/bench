# Preview and Print Readiness Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that preview_ready and print_ready are already present in starting_stock to avoid unnecessary installations that would void the image

## Possible Strategies
1. Direct submission check based on starting_stock contents
2. Use dependency management principles to avoid redundant installations

## Retrieved Lessons
- From dependency-cu03-cu03-r14: Print installation requires sequential validation but should not reinstall already-ready components
- From prerequisite-dependency-management: Never install components already present in starting_stock
- From dependency-cu03-cu03-r16: Raster installation checks demonstrate proper readiness verification patterns

## Execution Checklist
1. Confirm starting_stock contains "preview_ready" and "print_ready"
2. Verify no conflicting installations are needed (no components to install)
3. Use submit_installation when requirements are met

## Cautions
- Installing components that are already ready will permanently void the image
- Always verify starting_stock contents before any installation attempt
- Submission should only occur when both preview_ready and print_ready are confirmed

Current observations and environment feedback always override this skill.