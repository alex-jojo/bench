# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve the required outputs, leveraging existing Export readiness and available resources.

## Possible Strategies
1. Inspect current state to confirm Preview and Print are not already ready
2. Install missing components in sequence, respecting prerequisite constraints
3. Submit when all required outputs (export_ready, preview_ready, print_ready) are confirmed

## Retrieved Lessons
- Use standardized installation sequences for components with dependencies (dependency-cu09-cu09-r13)
- Follow sequential installation patterns for component dependencies (dependency-cu09-cu09-r07)

## Execution Checklist
1. [inspect] Verify available_outputs contains export_ready (already confirmed) and check status of preview_ready/print_ready
2. [install_preview] If preview_ready is not present, install the Preview component
3. [install_print] If print_ready is not present, install the Print component
4. [submit_installation] Submit when all required outputs are confirmed ready

## Cautions
- Avoid installing components that are already ready (e.g., export_ready)
- Verify work units are available before installation
- Follow exact installation order for components with dependencies
- Submit only when all required outputs (export_ready, preview_ready, print_ready) are confirmed
- If any installation fails due to missing prerequisites, investigate for unlisted dependencies