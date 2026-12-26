---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Dependency Check Protocol
1. **Always inspect** available_outputs before installing components
2. **Verify prerequisites** using `inspect` tool for each component
3. **Map dependency chains** based on task requirements
4. **Install in prerequisite order** to avoid irreversible failures

### Critical Workflow Checkpoints
1. **Verify required_output** first - Check if target output is achievable with current available_outputs
2. **Avoid optional components** like Preview, Screen, or Raster unless explicitly required by dependencies
3. **Submit immediately** upon achieving required_output to prevent resource exhaustion
4. **Dependency checks** - Confirm prerequisites (e.g., layout_ready, text_ready for preview_ready) exist before installation
5. **Continuous inspection** - Use inspect tool after each installation to validate new outputs and check for missing dependencies
6. **No irreversible actions** - Never install components that introduce unmet prerequisites or install irrelevant components (e.g., screen_ready when text_ready is already achieved)

### Installation Sequencing
Install components in order: Runtime → Glyph → Font → Text → Layout. Allocate one work unit per installation to preserve resources for submission. Validate available_outputs after each step to ensure no prerequisites are missing.


# Component upgrade skill

## Installation strategy

1. **Dependency Prioritization**: Always install runtime, glyph, and layout components first to establish foundational system functionality. Install prerequisites (e.g., Runtime, Glyph, Font) before dependent components like Text or Raster. Infer dependency order from component installation logic rather than explicit checks.

2. **Sequential Installation**: Install components in the order they appear in the tools dictionary when dependencies are implicit (validated in CU03-R17). Progressively add components that directly contribute to the required output (e.g., text → print → preview). Reorder strategically to preserve work units for critical steps.

3. **Output Verification**: Use `inspect` to confirm required outputs (like `print_ready`) are in `available_outputs` after each installation. Submit only when the required output (e.g., `screen_ready`) appears in `available_outputs` to prevent unnecessary installations.

4. **Resource Management**: Install components one at a time to maintain work units (target 7+ remaining). Validate `available_outputs` before each installation to avoid overusing units.

## Best Practices
1. **Sequential Installation**: Install components in the order they appear in the tools dictionary when dependencies are implicit (validated in CU03-R17).
2. **Progressive Verification**: Confirm output availability via `available_outputs` after each installation to avoid redundant steps.
3. **Target-Focused Submission**: Submit only when the required output (e.g., `screen_ready`) appears in `available_outputs` to prevent unnecessary installations.