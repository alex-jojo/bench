name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
1. Install components in the validated sequence: runtime → glyph → font → text → layout → pdf → export to achieve required_output
2. Submit only when all requested outputs are explicitly ready in available_outputs
3. Install only components directly required for the required_output (as per tool produces field)
4. Require inspect action before any install_* action to verify prerequisites
5. Prohibit installing non-required components beyond the minimal sequence
6. If required_output is directly produced by a single component, install that component alone and submit immediately