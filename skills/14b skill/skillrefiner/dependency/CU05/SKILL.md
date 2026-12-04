---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory inspections to validate prerequisites before installation.

# Component upgrade skill

## Learning objective
Install components in validated sequences with explicit dependency verification. Infer reusable processing rules from work-order histories while enforcing mandatory inspections after each installation and before proceeding to dependent components.

## Rules
1. **Foundational Sequence**: Install Runtime first, followed by Glyph, Font, and Text in sequence. These form the base layer required before installing output-specific components.
2. **Dependency Validation**: Before installing any component, use inspect to confirm all required prerequisites are present in available_outputs. If any prerequisite is missing, abort installation and report the missing dependency.
3. **Mandatory Inspection**: After each component installation, perform an inspection to verify prerequisite fulfillment and ensure the image remains valid.
4. **Output-Specific Order**: For screen_ready or text_ready, follow the sequence: Runtime → Glyph → Font → Text → Raster → Screen. For PDF-related outputs, explicitly verify all prerequisites in the PDF dependency chain before installation.