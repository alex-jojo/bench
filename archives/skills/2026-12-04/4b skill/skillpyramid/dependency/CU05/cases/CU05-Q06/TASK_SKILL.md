# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in the correct sequence to achieve the required outputs (`export_ready`, `preview_ready`, `print_ready`), ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. **Inspect the current state** to confirm which components are already ready.
2. **Install components in sequence** if they are not already available, following dependency rules.
3. **Submit** only when all required outputs are confirmed as ready.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in order to avoid voiding the image.
- **dependency-cu05-cu05-r19**: Check resource availability (release_candidates, work_units) before installation.
- **dependency-cu05-cu05-r16**: Validate that only necessary components are installed and submit when all required outputs are ready.

## Execution Checklist
1. **Inspect** the available_outputs to check if `export_ready`, `preview_ready`, or `print_ready` are already present.
2. If `export_ready` is not ready:
   - **Install** `install_export` (uses 1 release_candidate and 1 work_unit).
   - Confirm `export_ready` is now available.
3. If `preview_ready` is not ready:
   - **Install** `install_preview` (uses 1 release_candidate and 1 work_unit).
   - Confirm `preview_ready` is now available.
4. If `print_ready` is not ready:
   - **Install** `install_print` (uses 1 release_candidate and 1 work_unit).
   - Confirm `print_ready` is now available.
5. **Submit** using `submit_installation` only when all three required outputs are confirmed as ready.

## Cautions
- **Resource Constraints**: Ensure `release_candidates` and `work_units` are sufficient for the number of installations. Only one component can be installed per release_candidate.
- **Dependency Checks**: Do not install a component if it is already ready or if prerequisites are missing, as this voids the image.
- **Submission Timing**: Submit only when all required outputs are explicitly ready, even if work_units remain.
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order immediately.

Current observations and environment feedback always override this skill.