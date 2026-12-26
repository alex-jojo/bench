# Export and Print Installation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
System-component-installation to deliver a workstation with Export and Print components ready for use.

## Possible Strategies
1. Use inspect to validate initial state and confirm no prerequisites are missing
2. Install Export and Print components in sequence if not already ready
3. Submit only when both required outputs are explicitly confirmed

## Retrieved Lessons
- system-component-installation-framework: dependency-aware sequencing and submission-only-on-complete logic
- component-installation-dependency-management: prerequisite validation patterns
- component-installation-prerequisite-management: dependency-aware installation ordering

## Execution Checklist
1. **Inspect** the current image to confirm available_outputs is empty and resources (work_units=11, remaining_calls=13) are sufficient
2. **Install Export** using `install_export` if `export_ready` is not present in available_outputs
3. **Install Print** using `install_print` if `print_ready` is not present in available_outputs
4. **Submit** using `submit_installation` only when both `export_ready` and `print_ready` are explicitly confirmed in available_outputs

## Cautions
- Installing components with unmet prerequisites will permanently void the image
- Each installation consumes 1 work unit and 1 call
- Submission must only occur when both required outputs are explicitly ready
- Cannot reinstall components already marked as ready
- If any component installation fails, the order must be terminated immediately

Current observations and environment feedback always override this skill.