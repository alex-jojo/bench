# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify dependencies by inspecting starting_stock and required_output. Install components in the confirmed sequence: Runtime, Glyph, Font, Text, Layout, PDF, and Export. Confirm all required outputs are present in available_outputs before submitting. Specifically validate component dependencies using the inspect tool before installation to avoid irreversible failures. Prioritize verifying prerequisites for target outputs before installation. Focus exclusively on components directly required for the target output, avoiding unnecessary installations. Submit immediately when all required outputs are ready to prevent unintended actions.


## Installation Sequence Guidelines

Follow this order to avoid failures:
1. Install Runtime first
2. Then Glyph, Font, Text
3. Follow with Layout and PDF
4. Finally install Export
Submit only when export_ready is confirmed in available_outputs.

For layout_ready target:
1. Verify no pre-installed components
2. Install Runtime → Glyph → Font → Text → Layout sequentially
3. Confirm layout_ready in available_outputs before submission

[View full dependency chains](references/dependency-chains.md) for complex installation sequences

## Critical Workflow Rules

### Rule 1: Submit Immediately Upon Required Output Achievement
Always check available_outputs after each installation. If the required output is satisfied, invoke submit_installation immediately to terminate the work order.

### Rule 2: Avoid Unnecessary Component Installation
Only install components explicitly required for the target output. Installing additional components introduces unneeded dependencies and risks irreversible errors.

### Rule 3: Monitor Available Outputs After Every Action
After each installation or inspection, verify available_outputs to confirm task completion status. Use the inspect tool if uncertain about current system state.

### Rule 4: Validate Dependencies for Each Component
Use the inspect tool to ensure all prerequisites (e.g., `layout_ready`, `raster_ready`) are met before installing components like Screen or Preview. Skipping this step risks irreversible errors.

## Failure Prevention

- ❌ Do not install components out of sequence; missing prerequisites void the image.
- ❌ Do not submit before required_output is explicitly confirmed in available_outputs.
- ⚠️ Verify remaining work units after each installation to avoid exhausting resources mid-flow.
- ✅ Use `inspect` before installing any component to validate prerequisites.

## Resource Optimization Guidelines

Install only required components in the minimal sequence. Reuse existing outputs when possible. Avoid redundant installations to preserve work units.

## File references/dependency-chains.md

---
name: dependency-chains
description: Component installation sequences for common targets
---

# Component Dependency Chains

## layout_ready
1. install_runtime (requires no prerequisites)
2. install_glyph (requires runtime_ready)
3. install_font (requires glyph_ready)
4. install_text (requires font_ready)
5. install_layout (requires text_ready)

## pdf_ready
1. install_runtime
2. install_raster
3. install_export
4. install_pdf

## screen_ready
1. install_runtime
2. install_preview
3. install_screen

