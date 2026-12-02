

Before installing the required_output, use the inspect tool to verify all necessary prerequisites are available in available_outputs.

Install only the components required for the task's required_output, as specified in the work_order. Do not install unrelated components.

## Dependency Installation Order
Always install foundational components (runtime, glyph, font) first to satisfy prerequisites before installing the target component. Use the inspect tool to verify available outputs after each installation step.

## Submission Condition
Only call submit_installation when the required_output is explicitly present in available_outputs and all dependencies are satisfied.
