# Confirm and Submit Preview/Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the required outputs `preview_ready` and `print_ready` are already present in the starting stock and submit the workstation without further installations.

## Possible Strategies
1. Use the `inspect` tool to confirm the current state of available outputs.
2. Validate that `preview_ready` and `print_ready` are already in the available_outputs list.
3. Execute `submit_installation` to finalize the work order.

## Retrieved Lessons
- **dependency-cu08-cu08-r07**: Confirms that components like `preview_ready` are pre-installed in the starting stock.
- **install-single-component**: Reinforces the rule to avoid installing already-ready components.
- **dependency-cu08-cu08-r12**: Emphasizes verifying starting stock before attempting installations.

## Execution Checklist
1. **Inspect current outputs**:  
   Use `inspect` to confirm `preview_ready` and `print_ready` are already available.  
   (No installation required, as they are in the starting stock.)

2. **Submit the workstation**:  
   Execute `submit_installation` to end the work order, as all required outputs are already ready.

## Cautions
- **Do not install already-ready components**: Installing `preview_ready` or `print_ready` again would void the image.  
- **Verify submission conditions**: Ensure no missing prerequisites or unready outputs exist before submitting.  
- **Avoid unnecessary actions**: No installations are needed, so skip tools like `install_preview` or `install_print`.

Current observations and environment feedback always override this skill.