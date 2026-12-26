# Preview and Print Submission Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that preview_ready and print_ready are present in starting_stock and submit the work order without unnecessary installations

## Possible Strategies
1. Confirm preview_ready and print_ready exist in starting_stock using inspection
2. Verify no prerequisites are missing for these components
3. Submit immediately when both required outputs are confirmed

## Retrieved Lessons
- Print Installation Dependency Chain with Prerequisite Verification (dependency-cu10-cu10-r13) confirms the need to validate component readiness before submission
- Prerequisite Verification Sequence (prerequisite-verification-sequence) establishes methodology for checking component availability
- Glyph Installation Dependency (dependency-cu10-cu10-r05) demonstrates checking starting_stock for component readiness

## Execution Checklist
1. Use inspect tool to read available_outputs and confirm preview_ready and print_ready are present
2. Verify no prerequisites are missing for these components (check starting_stock)
3. Confirm remaining work units are sufficient for submission (costs 0 work units)
4. Execute submit_installation when both required outputs are confirmed

## Cautions
- Never install components that are already present in starting_stock (would void the image)
- Ensure both preview_ready and print_ready are confirmed before submission
- Avoid redundant installations that could trigger image voiding conditions
- Submission should only occur when both required outputs are explicitly present in available_outputs

Current observations and environment feedback always override this skill.