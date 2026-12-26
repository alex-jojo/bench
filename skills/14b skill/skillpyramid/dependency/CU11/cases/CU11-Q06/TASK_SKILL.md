# Export Preview Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation when they are missing from the initial stock, respecting dependencies and minimizing calls.

## Possible Strategies
1. Use `inspect` to verify current state and identify missing prerequisites
2. Install components in dependency-compliant order, reusing existing outputs
3. Submit only when all required outputs are confirmed

## Retrieved Lessons
- From **component-installation-prerequisite-management**: Ensure dependencies are resolved in sequence and validate prerequisites before installation
- From **dependency-cu11-cu11-r11**: Preview installation may require runtime, glyph, font, layout, pdf, screen (though not all may be strictly necessary)
- From **component-installation-dependency-management**: Submit only when all required outputs are confirmed in available_outputs

## Execution Checklist
1. **Inspect** the current image to verify available outputs and remaining resources
2. **Install Export** using `install_export` if not already present
3. **Install Preview** using `install_preview` after ensuring prerequisites are met (may require installing layout, pdf, screen if needed)
4. **Install Print** using `install_print` if not already present
5. **Submit** using `submit_installation` only when export_ready, preview_ready, and print_ready are all confirmed in available_outputs

## Cautions
- Avoid installing components with unmet prerequisites (risking irreversible image void)
- Do not reinstall components already present in available_outputs
- Minimize calls by reusing completed outputs and adhering to dependency order
- If Preview installation fails, consider installing missing prerequisites like layout, pdf, or screen before retrying

Current observations and environment feedback always override this skill.