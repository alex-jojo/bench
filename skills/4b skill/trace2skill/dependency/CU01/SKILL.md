---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Verify prerequisites** before installing any component. Check available_outputs and required_output to ensure all dependencies are met.
2. **Install components in dependency order**: Runtime → Glyph → Font → Text → Screen. Avoid installing unused components like Preview or Print unless required.
3. **Inspect available_outputs** first to identify pre-installed components and confirm prerequisites.
4. **Install only missing components** from available_outputs. Use `inspect` after each installation to verify output availability.
5. **Submit only when all requested outputs are ready** (e.g., text_ready) to avoid voiding the image.

### Validation Checks
- Ensure prerequisite components are available before installing dependent ones.
- Verify output names match required_output specifications.
- Avoid installing components already in starting_stock.
- Use `inspect` to confirm all required prerequisites before installation attempts.

### Dependency Order
Follow: Runtime → Glyph → Font → Text → Screen. Install each component only after its prerequisites are confirmed.

### Output Reuse
Review available_outputs after each step to determine which components can contribute to the required output.

### Critical Constraints
- Never install a component if its prerequisite is not already available.
- Submit immediately when all requested outputs are explicitly confirmed ready.
- Use `inspect` after each install to confirm component states before proceeding.

- See references/dependency-checks.md for detailed dependency verification patterns
