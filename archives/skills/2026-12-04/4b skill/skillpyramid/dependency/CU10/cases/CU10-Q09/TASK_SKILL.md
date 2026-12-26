# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, leveraging existing Export readiness and resource constraints.

## Possible Strategies
1. **Inspect current state** to confirm Preview and Print are not already ready.
2. **Install Preview** if not ready, ensuring no missing prerequisites.
3. **Install Print** if not ready, following dependency rules.
4. **Submit** when all required outputs (export_ready, preview_ready, print_ready) are confirmed.

## Retrieved Lessons
- **Resource Management**: Prioritize installations that do not consume excess work units (dependency-cu10-cu10-r01).
- **Dependency Order**: Install components in a sequence that satisfies prerequisites (sequential-component-installation-with-dependency-chains).

## Execution Checklist
1. **Inspect** the current available_outputs to check if `preview_ready` and `print_ready` are already present.
2. If `preview_ready` is not present:
   - **Install Preview** using `install_preview` (consumes 1 work unit).
3. If `print_ready` is not present:
   - **Install Print** using `install_print` (consumes 1 work unit).
4. **Submit** using `submit_installation` only when all three outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- **Pre-existing Components**: Installing a component that is already ready (e.g., `export_ready`) voids the image. Ensure `preview_ready` and `print_ready` are not already present before installation.
- **Work Unit Limits**: Install only if work units remain (start with 11, subtract 1 per installation).
- **Dependency Failures**: If an installation fails due to missing prerequisites, the image is voided. Avoid installing components without verifying prerequisites.
- **Submission Timing**: Submit only after all required outputs are explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.