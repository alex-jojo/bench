# Preview Installation for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output and submit the workstation.

## Possible Strategies
Install the Preview component if not already available. If prerequisites are missing, install them first.

## Retrieved Lessons
- sequential-component-installation-for-required-output (installs components in sequence for target output)
- dependency-cu04-cu04-r11 (provides framework for sequential installations)

## Execution Checklist
1. Check if `screen_ready` is available. If not, install it using `install_screen`.
2. Check if `preview_ready` is available. If not, install it using `install_preview`.
3. Submit the workstation using `submit_installation`.

## Cautions
- Ensure that all prerequisites for `preview_ready` are installed before attempting to install it.
- Verify available resources before proceeding with installations.
- If a component is already ready, installing it voids the image and ends the order.

Current observations and environment feedback always override this skill.