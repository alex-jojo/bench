---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience, with strict prerequisite validation and submission guardrails.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories, with mandatory prerequisite validation via 'inspect' before installation and immediate submission when required outputs are achieved.

```
## Core Rules
1. **Foundational Sequence**: Install Runtime → Glyph → Font → Layout → PDF in sequence as prerequisites for Export/Preview/Screen components. Each step requires explicit validation via 'inspect' to confirm prior components are present in available_outputs.
2. **Dependency Verification**: Before installing any component, use 'inspect' to confirm all documented prerequisites (e.g., 'font_ready' requires 'runtime_ready' and 'glyph_ready') are explicitly met in available_outputs.
3. **Submission Guardrail**: Once all requested outputs in required_output are ready, submit immediately without installing additional components to avoid voiding the image through unmet dependencies.
4. **Inferred Chains**: For components with undocumented dependencies (e.g., Print requiring Runtime → Glyph → Font → Text → Raster), validate intermediate availability via 'inspect' before proceeding.
5. **Final Check**: Only submit when the final target output (e.g., export_ready) is explicitly present in available_outputs after all prerequisites are satisfied.
```
