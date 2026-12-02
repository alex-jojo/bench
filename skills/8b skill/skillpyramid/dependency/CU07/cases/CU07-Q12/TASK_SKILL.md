# Preview and Print Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation once `preview_ready` and `print_ready` are confirmed in `available_outputs`, leveraging their presence in starting_stock to avoid redundant installations.

## Possible Strategies
1. **Direct Submission**: Since `preview_ready` and `print_ready` are explicitly listed in starting_stock, no installations are required. Submit immediately after verification.
2. **Inspection-First**: Use `inspect` to confirm both outputs are present in `available_outputs` before submission, ensuring no changes invalidated their readiness.

## Retrieved Lessons
- **dependency-cu07-cu07-r13**: Confirms `print_ready` is already available in starting_stock, eliminating installation needs.
- **dependency-cu07-cu07-r17**: Validates `preview_ready` exists in starting_stock, avoiding unnecessary steps.
- **runtime-glyph-installation**: Reinforces avoiding redundant installations of components already in starting_stock.

## Execution Checklist
- **Confirm Availability**: Use `inspect` to verify `preview_ready` and `print_ready` are in `available_outputs` (though guaranteed by starting_stock).
- **Submit Installation**: Execute `submit_installation` only if both required outputs are confirmed.

## Cautions
- **No Redundant Installs**: Installing `preview_ready` or `print_ready` (already present) would void the image. Avoid this.
- **Inspection Required**: Even if starting_stock guarantees readiness, inspecting ensures no environmental changes invalidated the state.
- **Zero Work Units Cost**: Submission consumes no work units, allowing efficient use of remaining calls.

Current observations and environment feedback always override this skill.