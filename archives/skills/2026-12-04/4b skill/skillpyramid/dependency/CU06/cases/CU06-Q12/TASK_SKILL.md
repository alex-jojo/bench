# Submit if Preview and Print are Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation when both Preview and Print components are already installed as per the starting stock, ensuring no unnecessary installations are performed.

## Possible Strategies
1. Verify that `preview_ready` and `print_ready` are already present in the starting stock.
2. Use the `inspect` tool to confirm the availability of both components.
3. Execute `submit_installation` to finalize the work order if both components are confirmed.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensures that all prerequisite components are installed in the correct order, though not required here since `preview_ready` and `print_ready` are already ready.
- **dependency-cu06-cu06-r14**: Confirms that `print_ready` requires `layout_ready`, which is already satisfied by the starting stock.

## Execution Checklist
1. **Inspect the current state** to verify `preview_ready` and `print_ready` are present:
   - Use `inspect` to read available_outputs and confirm both components are ready.
2. **Submit the installation** if both components are confirmed:
   - Execute `submit_installation` to end the work order.

## Cautions
- **Do not attempt to install** `preview` or `print` again, as it will void the image and end the order.
- **Always verify** the availability of `preview_ready` and `print_ready` via `inspect` before submission.
- **No installations** are required since both components are already in the starting stock.
- **Single-use rule**: Installing a component that is already ready voids the image, so avoid any unnecessary actions.