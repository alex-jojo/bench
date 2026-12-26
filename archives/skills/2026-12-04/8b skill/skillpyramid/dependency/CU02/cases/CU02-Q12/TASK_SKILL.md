# Confirm and Submit Preview & Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that Preview (`preview_ready`) and Print (`print_ready`) components are already available in starting_stock, then submit the installation without additional steps.

## Possible Strategies
- Direct submission after state verification since required outputs are already in starting_stock.
- Use inspection to confirm availability before submission.

## Retrieved Lessons
- **sequential-dependency-chain**: Inspection is critical to confirm prerequisites before submission, even if components are already present.
- **dependency-cu02-cu02-r11**: Preview readiness requires validation through inspection, even if it’s already in starting_stock.
- **dependency-cu02-cu02-r17**: Screen dependency checks (indirectly applicable) emphasize verifying state before irreversible actions.

## Execution Checklist
1. **Inspect Available Outputs**:  
   - Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
   - Verify no missing prerequisites (e.g., `runtime_ready` or others) that could invalidate the image.  

2. **Submit Installation**:  
   - Execute `submit_installation` only when both `preview_ready` and `print_ready` are confirmed.  

## Cautions
- Assumes `preview_ready` and `print_ready` are already in starting_stock. If missing, installation steps would be required but are not covered here.  
- No work units are consumed during inspection or submission.  
- Avoid installing unnecessary components (e.g., `font_ready`, `layout_ready`) as they could void the image if already present.  

Current observations and environment feedback always override this skill.