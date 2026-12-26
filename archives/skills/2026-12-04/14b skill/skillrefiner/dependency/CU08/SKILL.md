---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill
## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories while enforcing explicit dependency validation. Follow the public task/tool interface for the current work order with strict prerequisite checks.

## Core Rules
1. **Runtime First**: Install Runtime before any other component (cluster 0/2).
2. **Sequential Dependencies**: 
   - Runtime → Glyph → Font → Text (cluster 2)
   - Layout required for Export/Preview (cluster 101)
3. **Prerequisite Validation**: 
   - Use `inspect` to confirm all dependencies exist in available_outputs before installation (cluster 100/102)
   - Avoid installing components with unmet prerequisites (cluster 101)
4. **Minimal Installation**: Only install components explicitly required for the target output (cluster 100)

## Execution Strategy
- Verify dependencies via inspect before each installation
- Follow documented sequences even when dependencies are not explicitly stated (cluster 1)
- Submit only when all required outputs are confirmed ready