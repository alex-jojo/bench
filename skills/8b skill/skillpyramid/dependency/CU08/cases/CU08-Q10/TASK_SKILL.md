# Install Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to meet the target of having `preview_ready` for use, using the available tools and respecting resource limits.

## Possible Strategies
1. Verify `preview_ready` is not already in `available_outputs`
2. Install `preview_ready` using `install_preview`
3. Confirm all required outputs are ready
4. Submit installation

## Retrieved Lessons
- Use `inspect` to verify component availability before installation
- Ensure no missing prerequisites for installation
- Submit only when all requested outputs are ready

## Execution Checklist
1. **Check Availability**: Use `inspect` to confirm `preview_ready` is not in `available_outputs`
2. **Install Preview**: Execute `install_preview` to install the Preview component
3. **Verify Completion**: Confirm `preview_ready` is in `available_outputs` after installation
4. **Submit Installation**: Use `submit_installation` to finalize the work order

## Cautions
- Installing without verifying prerequisites voids the image
- Work units are limited (11 available)
- Submission requires all requested outputs to be ready
- Do not install if `preview_ready` is already present

Current observations and environment feedback always override this skill.