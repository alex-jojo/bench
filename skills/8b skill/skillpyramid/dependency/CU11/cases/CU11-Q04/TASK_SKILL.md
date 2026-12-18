# Install Print Dependencies and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the necessary components to achieve print_ready status and submit the workstation when all requirements are met.

## Possible Strategies
1. Verify existing outputs and resources
2. Install missing layout component if required
3. Install print component to produce print_ready
4. Submit installation when print_ready is available

## Retrieved Lessons
- **Foundation Sequence**: Requires runtime, glyph, and font components (already present in starting_stock)
- **Layout Dependency**: Must install layout_ready before print_ready (not in starting_stock)
- **Resource Management**: 2 work units required for layout and print installations

## Execution Checklist
1. **Inspect** current available_outputs and resources:
   - Confirm font_ready, glyph_ready, runtime_ready, text_ready are present
   - Verify layout_ready is missing
   - Check work_units ≥ 2 (current: 11)

2. **Install layout_ready**:
   - Use `install_layout` tool
   - Consumes 1 work unit (remaining: 10)
   - Produces layout_ready in available_outputs

3. **Install print_ready**:
   - Use `install_print` tool
   - Consumes 1 work unit (remaining: 9)
   - Produces print_ready in available_outputs

4. **Submit installation**:
   - Use `submit_installation` tool
   - Confirm print_ready is in available_outputs
   - End work order when submission succeeds

## Cautions
- Layout installation is critical prerequisite for print
- Work unit count must remain ≥0 throughout
- Do not install print without layout_ready (voids image)
- Submission only allowed when print_ready is explicitly available
Current observations and environment feedback always override this skill.