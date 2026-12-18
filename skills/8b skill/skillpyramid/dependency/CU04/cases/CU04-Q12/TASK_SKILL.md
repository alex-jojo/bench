# Confirm and Submit Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that `preview_ready` and `print_ready` are available in the available_outputs and submit the work order when all requirements are satisfied.

## Possible Strategies
1. Inspect the current state to confirm `preview_ready` and `print_ready` are present.
2. Validate resource availability (work_units, release_candidates) before submission.
3. Submit the installation once all prerequisites are met.

## Retrieved Lessons
- **install-runtime-glyph**: Ensures foundational components are installed before dependent workflows, though not required here as prerequisites are already met.
- **dependency-cu04-cu04-r11**: Highlights the need to confirm prerequisites for `preview_ready`, but these are already in starting_stock.
- **dependency-cu04-cu04-r14**: Emphasizes prerequisite checks for `print_ready`, which are also already satisfied.

## Execution Checklist
1. **Inspect Available Outputs**:  
   Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
   *Example*: