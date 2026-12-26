# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the target requirement of having both `preview_ready` and `print_ready` outputs available, while validating prerequisites and avoiding irreversible failures.

## Possible Strategies
1. **Prerequisite Validation**: Confirm that all required components for `preview_ready` and `print_ready` are available or install missing dependencies.
2. **Sequential Installation**: Install components in an order that avoids voiding the image due to missing prerequisites.
3. **Submission Check**: Submit only when both `preview_ready` and `print_ready` are explicitly confirmed in `available_outputs`.

## Retrieved Lessons
- **Print Installation**: `print_ready` is directly produced by `install_print` and does not require additional dependencies (dependency-cu12-cu12-r13).
- **Preview Prerequisites**: `preview_ready` may require `layout_ready` or other components not listed in starting_stock (dependency-cu12-cu12-r12). Install missing prerequisites before attempting `preview`.
- **Dependency Verification**: Always inspect `available_outputs` before installation to avoid irreversible failures (component-installation-dependency-verification).

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, and `text_ready` are present.  
2. **Install Layout (if missing)**: If `layout_ready` is not in `available_outputs`, install it via `install_layout` to satisfy potential Preview prerequisites.  
3. **Install Preview**: Execute `install_preview` only if `layout_ready` and other prerequisites are confirmed.  
4. **Install Print**: Directly use `install_print` to produce `print_ready`, as no dependencies are required.  
5. **Submit Installation**: Call `submit_installation` only when both `preview_ready` and `print_ready` are explicitly listed in `available_outputs`.

## Cautions
- **Void Risk**: Installing `preview` without required dependencies (e.g., `layout_ready`) permanently voids the image.  
- **Redundant Installs**: Avoid reinstalling components already in `available_outputs` to prevent irreversible failures.  
- **Work Unit Limits**: Use `inspect` to monitor remaining work units and prioritize critical installations.  
- **Submission Only When Ready**: Submit only when both required outputs are confirmed; premature submission fails the task.  

Current observations and environment feedback always override this skill.