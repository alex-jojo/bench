# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock and available_outputs before installation. Install components in this order: runtime → glyph → font → text → raster → layout → screen → preview. Confirm each installation produces its named output before proceeding. Check work units before each action; install only missing components. Validate all requested outputs are in available_outputs before submission. Key dependencies: runtime must precede glyph. Use `inspect` to verify readiness; avoid installing components already present in available_outputs.


## New Section

## Dependency Verification Checklist
- [ ] Cross-reference starting_stock with required_output for component dependencies
- [ ] Use `inspect` to confirm prerequisites exist in `available_outputs`
- [ ] Install only components directly required for the target output
- [ ] Reinspect after each installation to update `available_outputs`

## New Section

## Critical workflow
1. Use `inspect` to verify starting_stock and available_outputs
2. Install components in dependency order: runtime → glyph → font → text → raster → layout → screen → preview
3. Confirm each tool produces exactly one output as documented
4. Track work units (1 per installation attempt, 0 for submission)
5. Submit only when all requested outputs are in available_outputs

## New Section

## Resource Management
Consume 1 work unit per installation attempt. Always verify remaining work units before installation. Submission costs 0 units and is valid only when all requested outputs are ready.

- [workflow-patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Dependency Validation Checklist
- Cross-reference starting_stock with required_output
- Install components in prerequisite order
- Confirm output readiness with `inspect` before submission
- Never install components not in the task's documented dependencies

