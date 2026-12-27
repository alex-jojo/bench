# Install Preview for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required preview_ready output, as it is not present in the starting stock.

## Possible Strategies
Install the Preview component directly since it is not present in the starting stock and no prerequisites are missing.

## Retrieved Lessons
- Use sequential installation patterns when required (dependency-cu01-cu01-r07)
- Manage work units carefully (dependency-cu01-cu01-r16)

## Execution Checklist
1. Check available_outputs to confirm preview_ready is missing
2. Install Preview component using install_preview tool
3. Verify preview_ready is added to available_outputs
4. Submit workstation using submit_installation when preview_ready is confirmed

## Cautions
- Avoid installing components already present in starting_stock
- Ensure work_units are allocated for installation attempts
- Do not install components beyond the required output
- Submit only when all requested outputs (preview_ready) are fulfilled