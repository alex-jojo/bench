# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` when all prerequisite components (runtime, font, glyph, text, layout, pdf) are already installed.

## Possible Strategies
1. Confirm that `preview_ready` is not already installed via `inspect`.
2. Install the `preview_ready` component using `install_preview`.
3. Submit the installation once `preview_ready` is confirmed.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Confirms that all prerequisite components (runtime, font, glyph, text, layout, pdf) are already installed and ready.
- **dependency-cu06-cu06-r12**: Ensures no missing dependencies exist before installing Preview, as the prerequisites are already satisfied.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` is not already installed.
2. **Install Preview** using `install_preview` (no prerequisites missing, as confirmed by the starting_stock).
3. **Submit** the installation via `submit_installation` once `preview_ready` is achieved.

## Cautions
- **Prerequisite Check**: Ensure all components (runtime, font, glyph, text, layout, pdf) are installed before attempting to install Preview. Missing prerequisites will void the image.
- **Work Units**: Verify sufficient work units are available (11 in this case) for the installation.
- **Single-Use Rule**: Installing a component already ready or with missing prerequisites permanently voids the image. Avoid reinstallation of already ready components.
- **Submit Only When Ready**: Submit the installation only after `preview_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.