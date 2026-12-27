# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Rules
- Always verify prerequisites before installation
- Only install components explicitly required for the task
- Stop installing once required output is achieved

### Prerequisite Check
Before installing any component, confirm all dependencies are satisfied using `inspect`.

### Workflow Steps
1. Use `inspect` to verify starting stock and required outputs
2. Follow this sequence: install_runtime → install_glyph → install_font → install_text → install_layout → install_screen. Check remaining work units after each installation.
3. Verify "layout_ready" is achieved through this ordered installation sequence.
4. Submit immediately when all required outputs are ready. Avoid installing redundant components to prevent image voiding.

### Installation Checklist
1. Always inspect available_outputs and required_output before installing any component
2. Verify the required_output is not already ready
3. Install only components necessary for the required_output
4. Avoid installing components that are already available
5. Submit when all requested outputs are ready and no further installations are needed

### Required Output Focus
- Stay aligned with the required_output
- Do not install components that are not required for the target output
- If a component is already available, do not attempt to install it

For detailed dependency information, see [component-dependencies.md](references/component-dependencies.md).


## File references/component-dependencies.md

## Component Dependencies

### Prerequisite Checks
- Before installing any component, verify all required prerequisites are installed.
- Use the `inspect` tool to confirm dependencies are present.

### Reusing Outputs
- Check `available_outputs` after each step for pre-installed components.
- Avoid redundant installations by leveraging existing outputs.

### Dependency Flow
- Preview requires Layout and Font components.
- Raster depends on Preview and PDF.
- Print needs Raster and Layout.

