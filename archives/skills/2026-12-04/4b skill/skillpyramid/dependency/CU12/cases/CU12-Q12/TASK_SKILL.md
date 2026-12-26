# Check Preview and Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that the required outputs `preview_ready` and `print_ready` are already available in the starting stock before submission.

## Possible Strategies
- Inspect the current available outputs to confirm `preview_ready` and `print_ready` are present.
- Submit immediately if both outputs are confirmed available, as no installations are required.

## Retrieved Lessons
- **dependency-cu12-cu12-r13**: Confirmed that `print_ready` is achievable through valid installations, but in this case, it is already in starting_stock.
- **dependency-cu12-cu12-r17**: Verified that `preview_ready` and `print_ready` are pre-installed in the starting_stock, eliminating the need for additional installations.

## Execution Checklist
1. **Inspect available_outputs**: Confirm `preview_ready` and `print_ready` are present in the current image.
2. **Submit installation**: Use `submit_installation` to finalize the work order, as both required outputs are already ready.

## Cautions
- **No installations needed**: Since `preview_ready` and `print_ready` are already in starting_stock, no `install_*` actions are required.
- **Immediate submission**: Submit only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.
- **Avoid voiding the image**: Do not attempt to install components that are already ready, as this would void the image per the public rules.