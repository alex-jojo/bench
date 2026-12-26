# Install Missing Components for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring Export, Preview, and Print outputs when some components are already present in starting stock.

## Possible Strategies
1. Verify current state of required outputs (export_ready, preview_ready, print_ready)
2. Install Preview component if not already ready
3. Install Print component if not already ready
4. Submit installation when all required outputs are ready

## Retrieved Lessons
- **dependency-cu11-cu11-r08**: Installing components requires prerequisite validation to avoid image voiding. Always inspect available outputs before installing new components.
- **component-installation-with-dependency-chain-validation**: Install components in sequence with explicit prerequisite validation to avoid irreversible failures.
- **dependency-cu11-cu11-r17**: Installation order matters for dependencies. Verify if Preview is a prerequisite for Print before attempting installation.

## Execution Checklist
1. **Inspect** available_outputs to confirm current state of required outputs:
   - Check if `preview_ready` and `print_ready` are already present
   - Verify remaining work units and calls

2. **Install Preview** if missing:
   - Use `install_preview` only if `preview_ready` is not in available_outputs
   - Confirm `preview_ready` is added to available_outputs after installation

3. **Install Print** if missing:
   - Use `install_print` only if `print_ready` is not in available_outputs
   - Ensure `preview_ready` is already present (based on dependency analysis)
   - Confirm `print_ready` is added to available_outputs after installation

4. **Submit installation** when all required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs using `submit_installation`

## Cautions
- Installing components that are already ready will void the image
- Must verify component readiness before installation (use `inspect` first)
- Work units and remaining calls must be managed to avoid exhausting resources
- Submission should only occur when all required outputs are confirmed ready
- If `install_print` fails with "missing_processing_prerequisite", consider if `preview_ready` or other untested dependencies are missing

Current observations and environment feedback always override this skill.