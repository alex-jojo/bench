# Preview and Print Validation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component-readiness validation for Preview and Print outputs when already present in starting_stock

## Possible Strategies
Direct submission when required outputs are explicitly listed in starting_stock, avoiding any installation steps that would risk image voiding

## Retrieved Lessons
- dependency-cu04-cu04-r13: Print component installation sequence validation (confirms need for prerequisite checks)
- dependency-cu04-cu04-r15: Raster installation dependency checks for readiness (emphasizes validation before installation)
- dependency-cu04-cu04-r08: Layout installation prerequisite verification patterns (confirms risk of installing components with unmet dependencies)

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains both `preview_ready` and `print_ready` from starting_stock
2. Verify no installation steps are required as both components are already ready
3. Execute `submit_installation` immediately when readiness is confirmed

## Cautions
- Never install components that are already present in starting_stock (would consume work units and risk image voiding)
- Prioritize submission when required outputs are explicitly listed in starting_stock
- Verify no conflicting dependencies exist before submission (even though none are needed here)

Current observations and environment feedback always override this skill.