# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer and execute component dependency chains (e.g., Runtime → Glyph → Font → Text → Screen). Validate incremental outputs after each installation (e.g., confirm runtime_ready before proceeding). Submit immediately when all required outputs are fully realized.


## Critical Workflow Guidelines

1. **Inspect first**: Use the `inspect` tool to analyze available_outputs, episode_completed_operations, and starting_stock before any installation.
2. **Verify prerequisites**: Confirm all dependencies (e.g., `runtime_ready` for Export) are satisfied using inspection data.
3. **Install only required components**: Prioritize the dependency chain for required_output (e.g., `pdf_ready` may require `layout_ready`). Avoid installing glyph, raster, or preview unless explicitly needed.
4. **Submit immediately**: Execute `submit_installation` as soon as required_output is achieved. No additional installations after task completion.
5. **Dependency validation checklist**:
   - Always inspect before installing
   - Validate prerequisites via available_outputs
   - Prioritize target chain dependencies
   - Avoid assumptions about implicit dependencies
6. **Minimize actions**: Reuse existing outputs, avoid redundant installations, and submit promptly to conserve work units.


## Dependency Chain Strategy
1. Identify foundational components (Runtime, Glyph, Font, Text) required by target components (Screen, Preview, etc.)
2. Install prerequisites first, ensuring outputs like runtime_ready/glyph_ready are confirmed before proceeding
3. Avoid installing components with unmet dependencies (e.g., do not install Screen without Text_ready)


## Progressive Validation Checklist
After each installation:
- Confirm the produced output (e.g., font_ready) appears in available_outputs
- Verify no installation errors occurred in episode_completed_operations
- Skip redundant installations if output is already ready

## Submission Protocol
Only call submit_installation when:
- All required outputs are in available_outputs
- No remaining work units are needed for installation
- The final output (e.g., screen_ready) is fully realized


## Reference Materials
For detailed dependency chain analysis, see [references/dependency-chains.md](references/dependency-chains.md) when resolving complex prerequisite relationships. For component-specific dependencies, see [references/dependency-checks.md](references/dependency-checks.md).


## Minimize Tool Calls
Prioritize direct installation of required outputs. Avoid using the `inspect` tool unless necessary. Reuse already installed components to reduce total calls and work units consumed.


## File references/dependency-chains.md

---
name: dependency-chains
description: Analyze and resolve component dependency relationships
---

# Dependency Chain Analysis Guide

## Key Principles
1. **Runtime First**: Always install Runtime before any UI-related components (Screen, Preview)
2. **Export Last**: Export components should be installed after all rendering pipelines are complete
3. **Raster-Text Dependency**: Text rendering requires Raster components to be installed first

## Validation Checklist
- [ ] Use `inspect` to confirm prerequisite components are available
- [ ] Verify installation order matches dependency graph
- [ ] Confirm no circular dependencies exist in the chain

## File references/dependency-checks.md

---
name: dependency-checks
description: Component dependency relationships for the work order task.
---

# Component Dependency Reference

## Required Output Dependencies
- **text_ready**: Requires `font_ready` and `glyph_ready`
- **preview_ready**: Requires `layout_ready` and `raster_ready`
- **pdf_ready**: Requires `font_ready`, `glyph_ready`, and `export_ready`

## Installation Order Rules
1. Always install prerequisites before dependent components
2. Never install components not listed in the required_output
3. Use `inspect` to confirm available_outputs before installation

