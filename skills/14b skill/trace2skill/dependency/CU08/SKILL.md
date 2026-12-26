# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Verify Prerequisites First
Use the `inspect` tool to confirm all dependencies are met before installing any component. Check `episode_completed_operations` and `available_outputs` to infer hidden dependencies. Avoid installing components with unverified prerequisites to prevent irreversible image voiding.

### Minimal Installation Scope
Identify the exact required output (e.g., `glyph_ready`) from the task description. Install only components necessary to achieve the target output. If `font_ready` is the sole requirement, avoid installing unrelated components like PDF or Raster.

### Validation Checkpoints
- Before installation: Check `available_outputs` and `episode_completed_operations`
- After each installation: Verify if required_output is now satisfied
- If yes: Execute `submit_installation` immediately

### Critical Workflow Steps
1. Submit immediately when required_output is achieved, even if other components are installable
2. Use `inspect` to verify prerequisites for any component before installation
3. Only install components directly required for the target output
4. Validate after each step to ensure prerequisites for subsequent steps are satisfied

### Unified Dependency Installation Sequence
Install components in prerequisite order: Runtime → Glyph → Font → Text. Subsequent steps depend on the required output:
- For `screen_ready`: Continue with Screen
- For `preview_ready`: Continue with Screen → Preview
- For `print_ready`: Continue with Layout → Raster → Print
- For `raster_ready`: Continue with Layout → Raster
Verify each intermediate output is ready before proceeding.

### Submission Protocol
Only call `submit_installation` when the final required output (e.g., print_ready, screen_ready) is explicitly present in available_outputs. Validate work unit consumption matches installation steps to avoid resource exhaustion. For text_ready targets, ensure runtime_ready → glyph_ready → font_ready → text_ready are all confirmed before submission.

- [dependency-examples](references/dependency-examples.md)

- [dependency-patterns](references/dependency-patterns.md)


## File references/dependency-examples.md

---
name: dependency-examples
description: Common component dependencies observed in successful workflows
---

# Component Dependency Examples

## Prerequisite Chains
- **Runtime → Glyph**: `install_runtime` must succeed before `install_glyph`
- **Layout → Preview**: `layout_ready` is required for `preview_ready`
- **Font → Text**: `font_ready` enables `text_ready` installation

## Validation Rules
1. Never install a component if its prerequisite is missing
2. Use `inspect` to confirm prerequisites are met before installation
3. Document dependencies in your workflow steps

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Component installation prerequisites based on successful workflows
---

# Component Dependency Patterns

## Critical Installation Order (from CU08-R13)
To achieve `print_ready`, install components in this exact sequence:

1. **Runtime** (base system requirement)
2. **Glyph** (character rendering foundation)
3. **Font** (typeface support)
4. **Text** (text processing)
5. **Layout** (page arrangement)
6. **Raster** (image generation)
7. **Print** (final output)

## Alternate Paths
- For `screen_ready`: Runtime → Glyph → Font → Text → Screen
- For `preview_ready`: Runtime → Glyph → Font → Text → Screen → Preview
- For `text_ready`: Runtime → Glyph → Font → Text

## Validation Rules
- Never install a component before its prerequisites are met
- Confirm each installation adds the expected output to available_outputs
- Submit only when required_output is explicitly present

