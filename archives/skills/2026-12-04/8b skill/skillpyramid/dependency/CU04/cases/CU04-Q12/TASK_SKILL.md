# Preview and Print Workstation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation for final validation when both Preview and Print components are already confirmed ready in the starting_stock.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are explicitly listed in `available_outputs` using `inspect`
2. Confirm no missing prerequisites for required outputs (already satisfied in starting_stock)
3. Execute `submit_installation` when both outputs are confirmed available

## Retrieved Lessons
- **dependency-cu04-cu04-r12**: Preview installation prerequisites (like `layout_ready`) are already satisfied in starting_stock
- **dependency-cu04-cu04-r08**: Prioritize required outputs over non-essential components
- **dependency-cu04-cu04-r15**: Target outputs (`preview_ready`, `print_ready`) are explicitly available in starting_stock

## Execution Checklist
- ✅ Use `inspect` to verify `preview_ready` and `print_ready` are in `available_outputs`
- ✅ Confirm no missing prerequisites for required outputs (already satisfied)
- ✅ Execute `submit_installation` when both outputs are confirmed ready

## Cautions
- ❌ Installing already-ready components will void the image
- ⚠️ Must verify outputs are present before submission
- 📌 No work units are consumed during inspection or submission

Current observations and environment feedback always override this skill.