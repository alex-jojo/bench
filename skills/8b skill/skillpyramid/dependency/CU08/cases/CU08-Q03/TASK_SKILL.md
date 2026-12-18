# Install Print-Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) after verifying foundational dependencies and within resource constraints.

## Possible Strategies
1. Confirm starting_stock contains glyph_ready and runtime_ready
2. Install missing foundational components: font, text, layout
3. Install Print component
4. Submit when all required outputs are available

## Retrieved Lessons
- Use sequential-component-installation for foundational components
- Ensure layout_ready is present before installing print_ready
- Verify all outputs with inspect before submission

## Execution Checklist
1. Inspect available_outputs to confirm glyph_ready and runtime_ready are present
2. Install font_ready using install_font (requires runtime_ready)
3. Install text_ready using install_text (requires font_ready)
4. Install layout_ready using install_layout (requires text_ready)
5. Install print_ready using install_print (requires layout_ready)
6. Inspect available_outputs to confirm print_ready is present
7. Submit_installation when all required outputs are available

## Cautions
- Installing with missing prerequisites voids the image
- Limited work_units (11) - 4 installations will use 4 units
- Starting_stock already includes glyph_ready and runtime_ready
- Submit only when print_ready is confirmed in available_outputs
Current observations and environment feedback always override this skill.