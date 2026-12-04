# Preview and Print Validation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate that preview_ready and print_ready are already present in starting_stock and submit the work order without installing new components.

## Possible Strategies
Leverage the dependency validation pattern from runtime-glyph-font-text-chain to confirm required outputs exist in starting_stock, then use submission tool when prerequisites are met.

## Retrieved Lessons
- runtime-glyph-font-text-chain: Demonstrates how to validate foundational dependencies are already satisfied
- dependency-cu05-cu05-r14: Shows print installation prerequisites verification pattern

## Execution Checklist
1. Use `inspect` to confirm both preview_ready and print_ready are present in available_outputs
2. Verify no other components need installation based on starting_stock
3. Execute `submit_installation` when both required outputs are confirmed

## Cautions
- Do not reinstall components already marked as ready in starting_stock
- Submit only when both preview_ready and print_ready are explicitly present in available_outputs
- Avoid installing new components when the required outputs are already satisfied

Current observations and environment feedback always override this skill.