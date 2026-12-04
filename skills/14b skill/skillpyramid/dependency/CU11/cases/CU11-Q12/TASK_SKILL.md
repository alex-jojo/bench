# Preview and Print Delivery Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installation-verification for workstations requiring preview_ready AND print_ready when both are already present in starting_stock.

## Possible Strategies
Verify that required outputs are already present in starting_stock, then submit without additional installations to minimize calls.

## Retrieved Lessons
- dependency-cu11-cu11-r14: Print Component Dependency Analysis (confirms print_ready is already present)
- dependency-cu11-cu11-r12: Preview Dependency on Layout (confirms preview_ready is already present with layout_ready dependency satisfied)

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains both preview_ready and print_ready
2. Use `submit_installation` when verification succeeds

## Cautions
- Installing components already present in starting_stock would void the image
- Must rely solely on inspection and submission when prerequisites are already satisfied
- Avoid any installation attempts as they will consume work units without benefit

Current observations and environment feedback always override this skill.