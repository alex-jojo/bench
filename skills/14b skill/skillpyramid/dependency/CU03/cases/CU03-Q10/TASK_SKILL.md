# Preview Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component on a workstation with runtime dependencies already satisfied, minimizing calls and ensuring valid installation.

## Possible Strategies
1. Confirm that runtime_ready is present in the starting_stock
2. Install Preview directly if no conflicting installations exist
3. Submit when preview_ready is achieved

## Retrieved Lessons
- From sequential-component-installation-with-runtime-prerequisites: Always verify prerequisite components before installation
- From component-installation-prerequisite-sequence: Use inspection to validate dependencies before installing
- From dependency-cu03-cu03-r06: Avoid installing Preview if untested prerequisites might exist

## Execution Checklist
1. **Inspect** the current available_outputs to confirm runtime_ready is present
2. **Install Preview** using install_preview if not already present
3. **Submit** using submit_installation when preview_ready is confirmed

## Cautions
- Avoid installing Preview if runtime_ready is missing
- Prioritize reusing existing components to minimize calls
- Minimize calls by verifying readiness before installation
- If Preview installation fails, the image will be voided and the order ends

Current observations and environment feedback always override this skill.