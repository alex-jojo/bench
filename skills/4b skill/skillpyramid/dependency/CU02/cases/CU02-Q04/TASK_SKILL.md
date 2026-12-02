# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` output when it is not already present in the starting stock.

## Possible Strategies
1. **Inspect** the current available outputs to confirm `print_ready` is not already present.
2. **Install** the `Print` component using the `install_print` tool if it is not already available.
3. **Submit** the installation once `print_ready` is confirmed as ready.

## Retrieved Lessons
- **dependency-cu02-cu02-r06**: Install only the required component (Print) and submit immediately.
- **dependency-cu02-cu02-r15**: Ensure dependency constraints are respected (e.g., `runtime_ready` is already present).

## Execution Checklist
1. **Inspect** the current image to verify `print_ready` is not in `available_outputs`:
   - Use `inspect` to confirm `print_ready` is not already ready.
2. **Install** the `Print` component:
   - Execute `install_print` to install the locked Print component.
   - This action produces `print_ready`.
3. **Submit** the installation:
   - Execute `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Do not install** `print_ready` if it is already present in `available_outputs`, as this will void the image.
- **Ensure** no missing prerequisites exist for `print_ready` (e.g., `runtime_ready` is already installed).
- **Use only** the `install_print` and `submit_installation` actions from the provided `action_space`.
- **Limit** installations to the minimum required to achieve `print_ready`.

Current observations and environment feedback always override this skill.