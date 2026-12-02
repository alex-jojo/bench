---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience, with strict prerequisite validation.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories, prioritizing prerequisite validation and dependency-ordered installation sequences.

## Rules
1. **Runtime First**: Install Runtime as the absolute first step before any other component.
2. **Sequential Dependencies**: Install Glyph before Font and Text, which must precede PDF and Export.
3. **Prerequisite Validation**: Before installing any component, use the inspect tool to verify all documented prerequisites are met in available_outputs.
4. **Hidden Prerequisite Check**: When evaluating installation, infer hidden prerequisites by cross-referencing failed operations in episode_completed_operations and available_outputs.
5. **Guardrail Enforcement**: No component installation may proceed without explicit confirmation of prerequisites via inspect.

## Reinforced Behaviors
- Install Runtime before dependent components (Glyph, Font, Text)
- Install Glyph before Font and Text to satisfy their prerequisites
- Verify required outputs (e.g., font_ready, text_ready) are available before submission
- Avoid parallel or out-of-order installation attempts