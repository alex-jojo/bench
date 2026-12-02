# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the required outputs, ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. **Inspect current available outputs** to verify if Export and Preview are already ready.
2. **Install Export** if it is not ready, as it is a standalone component that does not require prerequisites.
3. **Install Layout** to satisfy the prerequisite for Preview, if not already present.
4. **Install Preview** if it is not ready, ensuring Layout is installed first.
5. **Submit** the work order once both Export and Preview are ready.

## Retrieved Lessons
- **dependency-cu07-cu07-r01**: Install Export directly produces `export_ready` without additional dependencies.
- **dependency-cu07-cu07-r12**: Preview requires `layout_ready`, which must be installed before Preview can be successfully installed.
- **dependency-cu07-cu07-r04**: Install components in sequence to ensure prerequisites are met.

## Execution Checklist
1. **Inspect** the current available outputs to check if `export_ready` and `preview_ready` are already present.
2. If `export_ready` is not present, **install_export** to produce it.
3. If `layout_ready` is not present, **install_layout** to satisfy the prerequisite for Preview.
4. If `preview_ready` is not present, **install_preview** after ensuring `layout_ready` is installed.
5. **Submit_installation** once both `export_ready` and `preview_ready` are confirmed in the available outputs.

## Cautions
- **Resource Constraints**: Only one release candidate is available, so ensure installations are prioritized correctly.
- **Prerequisite Check**: Preview requires `layout_ready`, which must be installed first. Failure to install it will prevent Preview from being installed.
- **Single-Use Installation**: Installing a component that is already ready voids the image. Always verify readiness before installation.
- **Work Unit Management**: Use work units efficiently to avoid running out before completing all required installations.