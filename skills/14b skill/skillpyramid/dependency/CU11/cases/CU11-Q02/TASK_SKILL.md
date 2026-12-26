# Export Component Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
System component installation for achieving export_ready output when prerequisites are already satisfied

## Possible Strategies
Install the Export component directly since it is the sole required output and no dependencies are indicated in the starting_stock. Reuse existing components and minimize calls.

## Retrieved Lessons
- component-installation-prerequisite-management: General pattern for handling component installations with dependency awareness
- dependency-cu11-cu11-r20: Demonstrates text installation context relevant to existing starting_stock components
- component-installation-dependency-management: High-level sequencing logic for system components

## Execution Checklist
1. Use `inspect` to verify export_ready is not already present in available_outputs
2. Execute `install_export` to produce export_ready (only if not already present)
3. Confirm export_ready appears in available_outputs after installation
4. Use `submit_installation` when export_ready is confirmed in available_outputs

## Cautions
- Must not install Export if it is already present to avoid voiding the image
- Must verify no hidden dependencies exist for Export installation (though none are indicated in this context)
- Must account for work unit consumption during installation (1 unit required for install_export)
- Avoid installing unnecessary components beyond what's required for export_ready

Current observations and environment feedback always override this skill.