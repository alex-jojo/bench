# Preview and Print Installation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure `preview_ready` and `print_ready` are confirmed from starting_stock and submit the workstation when requirements are met.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are present in `starting_stock` before any installation
2. Use `inspect` to confirm these outputs are available without needing additional installations
3. Submit immediately when required outputs are validated

## Retrieved Lessons
- From dependency-cu02-cu02-r16: Validate dependencies before installation - in this case, required outputs are already present
- From linear-dependency-resolution-framework: Sequential dependency verification confirms no missing prerequisites
- From dependency-cu02-cu02-r11: Submission occurs when required output is present, regardless of other components

## Execution Checklist
- [ ] **Inspect** available_outputs to confirm `preview_ready` and `print_ready` are in starting_stock
- [ ] **Submit_installation** when both required outputs are verified as ready

## Cautions
- Do not install components already present in starting_stock (font_ready, glyph_ready, etc.)
- No missing prerequisites for required_output (preview_ready AND print_ready)
- Submission must occur only when both requested outputs are confirmed ready

Current observations and environment feedback always override this skill.