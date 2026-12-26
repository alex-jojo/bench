# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on the workstation after ensuring all prerequisite components (font, glyph, layout, pdf, runtime, text) are already present in the starting stock.

## Possible Strategies
1. Verify that Preview and Print are not already installed.
2. Install Text if it is missing (as it is a prerequisite for Preview).
3. Install Preview after confirming all prerequisites are met.
4. Install Print after Preview is installed.
5. Submit the installation when all required outputs (export_ready, preview_ready, print_ready) are confirmed.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensure all prerequisite components (runtime, glyph, font, text, layout, pdf) are installed in order.
- **dependency-cu06-cu06-r12**: Prevent failed Preview installation by verifying all prerequisites are met.

## Execution Checklist
1. **Inspect** the current state to confirm Preview and Print are not ready.
2. **Install Text** if it is not already ready (required for Preview).
3. **Install Preview** after confirming all prerequisites (font, glyph, layout, pdf, runtime, text) are ready.
4. **Install Print** after Preview is installed.
5. **Submit** the installation when all required outputs (export_ready, preview_ready, print_ready) are confirmed.

## Cautions
- Installing a component that is already ready will void the image. Always inspect before installation.
- If a prerequisite is missing, the installation of Preview or Print will fail, voiding the image.
- Follow the strict order of prerequisite installations to avoid voiding the image.