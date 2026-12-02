# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to meet the required output, respecting resource constraints and dependency rules.

## Possible Strategies
1. **Inspect Current State**: Use `inspect` to verify available outputs and remaining resources.
2. **Install Missing Components**: Install `install_export` and `install_preview` in the correct order, ensuring prerequisites are met.
3. **Submit Upon Completion**: Use `submit_installation` once both `export_ready` and `preview_ready` are present.

## Retrieved Lessons
- **Dependency Management**: Use the `dependency-chain-execution-framework` to ensure components are installed in the correct order.
- **Resource Optimization**: Follow the `component-installation-dependency-chain` to minimize work unit usage.
- **Resource Constraints**: Adhere to the `dependency-cu12-cu12-r13` lesson to avoid overusing work units.

## Execution Checklist
1. **Inspect**: Confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`) and remaining resources (`work_units`: 11, `release_candidates`: 1).
2. **Install Export**: Use `install_export` to produce `export_ready`.
3. **Install Preview**: Use `install_preview` to produce `preview_ready`.
4. **Submit**: Use `submit_installation` once both `export_ready` and `preview_ready` are in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing before installing `install_preview`. If prerequisites are missing, the installation will void the image.
- **Resource Management**: Monitor work units and release candidates to avoid exceeding limits.
- **Order Compliance**: Install components in the correct sequence to avoid voiding the image due to missing dependencies.

Current observations and environment feedback always override this skill.