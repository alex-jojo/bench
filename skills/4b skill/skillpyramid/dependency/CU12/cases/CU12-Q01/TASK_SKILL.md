# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required outputs, ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. **Inspect the current state** to confirm Export and Preview are not ready.
2. **Install Export** using the `install_export` tool, which produces `export_ready`.
3. **Install Preview** using the `install_preview` tool, which produces `preview_ready`.
4. **Submit** the installation once both components are ready.

## Retrieved Lessons
- **dependency-cu12-cu12-r01**: Installing components in a specific sequence (e.g., `install_runtime`, `install_glyph`, `install_font`, etc.) ensures prerequisites are met.
- **dependency-cu12-cu12-r17**: Resource management is critical, ensuring no prerequisites are missing before installation.

## Execution Checklist
1. **Inspect** the current state to confirm `export_ready` and `preview_ready` are not present.
2. **Install Export** using `install_export` if not already ready.
3. **Install Preview** using `install_preview` if not already ready.
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- **Release Candidates**: Only one installation can be performed due to the limited `release_candidates` resource. Ensure the order of installations avoids voiding the image.
- **Prerequisites**: Verify that no prerequisites are missing before installing Export or Preview. Installing a component with missing prerequisites voids the image and ends the order.
- **Work Units**: Use available work units efficiently to avoid exceeding the limit.