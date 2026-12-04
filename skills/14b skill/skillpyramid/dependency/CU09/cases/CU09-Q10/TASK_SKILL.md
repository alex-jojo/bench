# Preview Installation Minimal

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-component installation to achieve preview_ready as the sole required output.

## Possible Strategies
Install Preview directly if no prerequisites are unmet, then submit immediately. If dependencies exist, resolve them first using sequential verification.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Verify prerequisites before installation and reuse existing outputs to avoid redundant work.
- **dependency-cu09-cu09-r08**: Submit immediately after the required output is ready to avoid unnecessary installations.
- **dependency-cu09-cu09-r06**: Be aware of potential hidden prerequisites for components like Preview, even if not explicitly stated.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` is not already present in `available_outputs`.
2. **Install Preview** using `install_preview` if no prerequisites are unmet (based on inferred dependencies from past experiences).
3. **Submit** using `submit_installation` immediately after `preview_ready` appears in `available_outputs`.

## Cautions
- Installing Preview when other components (e.g., `text_ready`, `screen_ready`) are missing may void the image if hidden dependencies exist.
- Always verify that no prerequisites are unmet before installing Preview, even if tool descriptions do not explicitly state them.
- Work units are limited (11 available), but installation only requires 1 unit. Avoid wasting resources on unnecessary steps.

Current observations and environment feedback always override this skill.