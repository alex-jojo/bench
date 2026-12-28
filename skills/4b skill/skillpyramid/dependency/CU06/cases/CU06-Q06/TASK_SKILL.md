# Install Export, Preview, and Print for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to achieve the required outputs within resource constraints.

## Possible Strategies
1. **Inspect Current State**: Check available_outputs to identify missing components.
2. **Install Prerequisites**: Install required components in the correct order to satisfy dependencies.
3. **Install Target Components**: Install Export, Preview, and Print sequentially.
4. **Submit When Ready**: Confirm all required outputs are ready before submission.

## Retrieved Lessons
- **Ordered Installation**: Follow dependency chains to ensure components are installed in the correct order.
- **Preview Readiness**: Install `install_screen` before `install_preview` if not already present.
- **Print Readiness**: Install `install_layout` before `install_print` if not already present.

## Execution Checklist
1. **Inspect Current State**:
   - Use `inspect` to check available_outputs and remaining resources.
   - Confirm `export_ready`, `preview_ready`, and `print_ready` are not already present.

2. **Install Prerequisites**:
   - If `screen_ready` is not present, install `install_screen`.
   - If `layout_ready` is not present, install `install_layout`.

3. **Install Target Components**:
   - Install `install_export` if `export_ready` is not present.
   - Install `install_preview` if `preview_ready` is not present.
   - Install `install_print` if `print_ready` is not present.

4. **Submit When Ready**:
   - Confirm `export_ready`, `preview_ready`, and `print_ready` are all present in available_outputs.
   - Use `submit_installation` to end the work order.

## Cautions
- **Avoid Reinstalling**: Do not install components already marked as ready to prevent voiding the image.
- **Monitor Resources**: Track work units and remaining calls to avoid resource exhaustion.
- **Dependency Order**: Ensure components are installed in the correct sequence to meet dependencies.
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image, so verify all dependencies are met before installation.

Current observations and environment feedback always override this skill.