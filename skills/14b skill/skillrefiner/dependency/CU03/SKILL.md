---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Runtime First:** Install Runtime before any component that depends on it (Glyph, Font, Text, Layout, Print, Screen, Preview) to ensure foundational system readiness.
2. **Dependency Chain:** Follow sequential installation order: Runtime → Glyph → Font → Raster → [Layout/Text/Print/Screen/Preview] → PDF/Export. Verify prerequisites via `inspect` before installing dependent components.
3. **Immediate Submission:** Submit immediately when any required_output is ready. Avoid unnecessary installations unless they are prerequisites for the required output.
4. **Prerequisite Validation:** Before installing a component, inspect available_outputs to confirm all required dependencies are present. Special cases: Preview requires Export and Runtime; PDF requires Layout and Font.
5. **Failure Prevention:** Do not assume partial prerequisites are sufficient. All dependencies must be explicitly verified.