# Preview and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal calls, adhering to dependency requirements and resource constraints.

## Possible Strategies
1. **Inspect** the current state to confirm available outputs and resources
2. **Install Preview** component if not already present
3. **Install Print** component if not already present
4. **Submit** when both required outputs are confirmed

## Retrieved Lessons
- **Component Installation Prerequisite Management**: Ensures proper sequencing and validation by checking prerequisites before installation
- **Preview Installation Sequence**: Demonstrates that Preview may require foundational components like runtime, font, and glyph which are already present in the starting stock
- **System Component Installation Framework**: Provides high-level guidance for ordered installation with dependency validation

## Execution Checklist
1. **Inspect** the current image to verify available outputs and remaining resources
   - Confirm starting_stock contains font_ready, glyph_ready, runtime_ready
   - Verify no conflicting installations are present
2. **Install Preview** component using `install_preview` if not already ready
   - Ensure no missing prerequisites (validate via inspect)
3. **Install Print** component using `install_print` if not already ready
   - Ensure no missing prerequisites (validate via inspect)
4. **Submit** using `submit_installation` only when both preview_ready AND print_ready are confirmed in available_outputs

## Cautions
- Avoid installing components with unmet prerequisites (risking irreversible image void)
- Do not reinstall components already present in available_outputs
- Monitor work_units to prevent installation failures
- Confirm no conflicting installations in starting_stock
- If dependencies for Preview or Print are unmet, install them first but this task only requires Preview and Print

Current observations and environment feedback always override this skill.