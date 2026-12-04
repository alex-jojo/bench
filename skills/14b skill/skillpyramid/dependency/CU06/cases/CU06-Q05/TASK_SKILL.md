# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with preloaded Font, Glyph, and Runtime components, ensuring required outputs are achieved with minimal calls.

## Possible Strategies
Follow the sequential prerequisite fulfillment pattern, installing only required components in order and submitting immediately upon achieving target outputs. Verify dependencies through inspection before installation.

## Retrieved Lessons
- **sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation**: Confirms the need to install prerequisites in sequence and submit immediately after achieving required outputs.
- **dependency-cu06-cu06-r06**: Highlights potential hidden dependencies for Preview and Print, requiring verification before installation.
- **component-installation-dependency-chain**: Reinforces the importance of verifying prerequisites and avoiding untested components.

## Execution Checklist
1. **Inspect** to confirm current available_outputs and remaining resources.
2. **Install Preview** using `install_preview` if no prerequisites are missing.
3. **Install Print** using `install_print` if no prerequisites are missing.
4. **Submit** using `submit_installation` once both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Avoid installing components with unverified prerequisites (e.g., Preview may require export_ready or layout_ready).
- Submit immediately after achieving required outputs to prevent unnecessary calls.
- Installing components not required for the target output risks voiding the image due to unmet dependencies.

Current observations and environment feedback always override this skill.