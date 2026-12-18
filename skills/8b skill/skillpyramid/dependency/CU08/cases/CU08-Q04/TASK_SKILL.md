# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component and submit the workstation once print_ready is achieved.

## Possible Strategies
Install the missing components required for print_ready, then submit the installation.

## Retrieved Lessons
- dependency-cu08-cu08-r14: Install print_ready after foundational components.
- sequential-component-installation: Use shared dependency chain for multiple outputs.

## Execution Checklist
1. **Inspect** available_outputs and resources to confirm current state.
2. **Install pdf_ready** using `install_pdf` if not already present.
3. **Install print_ready** using `install_print`.
4. **Submit_installation** once all required outputs are ready.

## Cautions
- Ensure all prerequisites for print_ready are met before installation.
- Verify that no missing components are installed, as this can void the image.
- Check remaining work units before installation to avoid failed attempts.

Current observations and environment feedback always override this skill.