# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components when foundational dependencies (font, glyph, layout, runtime, text) are already present in starting_stock, then submit the installation once both outputs are ready.

## Possible Strategies
1. Verify foundational components are present in starting_stock
2. Install Preview component to produce preview_ready
3. Install Print component to produce print_ready
4. Submit installation when both required outputs are available

## Retrieved Lessons
- **Foundation Validation**: Confirm runtime, glyph, font, layout, and text components are already present in starting_stock (no need to reinstall)
- **Direct Installation**: Install Preview and Print components directly since their prerequisites are satisfied
- **Resource Management**: Track work_units (11 available) and remaining_calls (13) to ensure sufficient resources for installation and submission

## Execution Checklist
- [ ] Inspect available_outputs to confirm starting_stock components (font_ready, glyph_ready, layout_ready, runtime_ready, text_ready)
- [ ] Install Preview component using `install_preview` to produce `preview_ready`
- [ ] Install Print component using `install_print` to produce `print_ready`
- [ ] Submit installation using `submit_installation` when both `preview_ready` and `print_ready` are confirmed in available_outputs

## Cautions
- Ensure no work_units are exhausted during installation (11 available, 2 units used for installations)
- Avoid installing duplicate components (already verified in starting_stock)
- Confirm all prerequisites for Preview and Print are met before installation
- Submit only when both required outputs are available to prevent invalid submissions

Current observations and environment feedback always override this skill.