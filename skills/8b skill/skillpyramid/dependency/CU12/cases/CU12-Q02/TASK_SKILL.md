# Export Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component and submit the workstation when export_ready is achieved.

## Possible Strategies
Install the Export component directly since it's the required output and no dependencies are specified. Submit once installed.

## Retrieved Lessons
- Ensure no prerequisites are missing for install_export (though none are specified).
- Avoid redundant installations to prevent voiding the image.

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready is not present.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Submit Installation** with `submit_installation` once `export_ready` is confirmed in `available_outputs`.

## Cautions
- Installing Export without prerequisites (if any) may void the image.
- Ensure `export_ready` is the only required output to avoid unnecessary installations.
- Work units are limited (11 available), so use calls efficiently.

Current observations and environment feedback always override this skill.