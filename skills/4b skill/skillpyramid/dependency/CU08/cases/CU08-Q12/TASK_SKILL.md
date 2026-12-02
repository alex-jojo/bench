# Confirm and Submit Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the workstation has Preview and Print components ready and submit the installation to complete the work order.

## Possible Strategies
- Inspect the current state to confirm `preview_ready` and `print_ready` are already available.
- Submit the work order immediately since both required outputs are pre-installed.

## Retrieved Lessons
- **sequential-component-installation-framework**: Prerequisite verification is unnecessary here as required outputs are already in starting stock.
- **dependency-cu08-cu08-r16**: Output confirmation confirms no additional installations are needed for the target.

## Execution Checklist
- **Inspect** the current state to verify `preview_ready` and `print_ready` are present.
- **Submit** the work order using `submit_installation` when both outputs are confirmed.

## Cautions
- No installations are required as `preview_ready` and `print_ready` are already in starting stock.
- Avoid unnecessary actions that could void the image (e.g., installing redundant components).
- Submit immediately upon verification to avoid work unit exhaustion or irreversible failures.

Current observations and environment feedback always override this skill.