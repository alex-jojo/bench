# Install Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` when it is not already present in the starting stock.

## Possible Strategies
1. **Inspect current state** to verify `print_ready` is not already present.
2. **Install the Print component** if it is missing.
3. **Submit the installation** once `print_ready` is achieved.

## Retrieved Lessons
- **dependency-cu10-cu10-r13**: Use a sequential installation pattern to ensure components are installed in the correct order.
- **dependency-cu10-cu10-r16**: Target-oriented installation ensures the correct component is installed for the required output.

## Execution Checklist
1. **[inspect]**: Check available_outputs to confirm `print_ready` is not already present.
2. **[install_print]**: Install the Print component if it is missing.
3. **[submit_installation]**: Submit the work image once `print_ready` is explicitly present in available_outputs.

## Cautions
- Ensure no prerequisites are missing; installation voids the image if prerequisites are unmet.
- Only submit when all requested outputs (`print_ready`) are ready.
- Do not reinstall components that are already ready, as this voids the image.