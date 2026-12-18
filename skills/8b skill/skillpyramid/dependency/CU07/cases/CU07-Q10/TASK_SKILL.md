# Install Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` component to deliver the workstation as requested, ensuring all prerequisites are met.

## Possible Strategies
Install the `preview` component directly after verifying all prerequisites from the starting stock are available. Since `layout_ready`, `text_ready`, and other required components are already present, no additional installations are needed beyond `preview`.

## Retrieved Lessons
- **dependency-cu07-cu07-r12**: Preview requires a validated prerequisite sequence, but starting stock already includes `layout_ready`, `text_ready`, and others. No further steps are needed.
- **dependency-cu07-cu07-r02**: Confirm `export_ready` and other dependencies are present before proceeding.

## Execution Checklist
1. **Inspect** available outputs to confirm `preview_ready` is not already available.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Submit** the work image once `preview_ready` is confirmed.

## Cautions
- Assumes all prerequisites (e.g., `layout_ready`, `text_ready`) are met by the starting stock.
- No additional installations are required based on current observations.
- Ensure sufficient work units (11 available) for installation and submission.