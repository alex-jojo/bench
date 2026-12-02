# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to fulfill the required output of `preview_ready` and `print_ready`, leveraging existing starting stock components (font_ready, glyph_ready, runtime_ready) to minimize resource usage.

## Possible Strategies
1. **Inspect Current State**: Confirm available outputs and remaining resources using `inspect` to ensure no prerequisites are missing.
2. **Install Preview**: Use `install_preview` to activate the Preview component, as it is not in the starting stock.
3. **Install Print**: Use `install_print` to activate the Print component, assuming no additional prerequisites are required beyond the starting stock.
4. **Submit**: Finalize the work order once both `preview_ready` and `print_ready` are confirmed.

## Retrieved Lessons
- **dependency-cu12-cu12-r13**: Install components in sequence to avoid conflicts and ensure prerequisites are met.
- **component-installation-dependency-chain**: Follow a dependency-driven sequence to achieve required outputs efficiently.

## Execution Checklist
1. **Inspect** the current state to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available (already confirmed from starting stock).
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist for `install_preview` or `install_print` before installation. The starting stock includes `runtime_ready`, which may be a prerequisite for `print_ready`, but this is not explicitly documented in the rules.
- **Resource Management**: Each installation consumes one work unit. Monitor remaining work units to avoid exceeding limits.
- **No Redundant Installations**: Do not reinstall components already present in the starting stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image. Verify prerequisites are met before installation.

Current observations and environment feedback always override this skill.