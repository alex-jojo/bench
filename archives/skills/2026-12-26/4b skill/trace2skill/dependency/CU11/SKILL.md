# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Prerequisite Check**: Always use `inspect` to verify available_outputs and dependencies before installation
2. **Required Output Focus**: Prioritize `preview_ready` (and other required outputs) over redundant installations
3. **Reuse Starting Stock**: Leverage pre-installed components like `runtime_ready`
4. **Dependency Validation**: Check public rules for component dependencies (e.g., Screen) before installation
5. **Submit When Ready**: Immediately submit when all requested outputs are confirmed in available_outputs
6. **No Unnecessary Installs**: Install only components directly needed for required_output
7. **State Validation**: Use `inspect` to confirm work image state before each installation step

### Key Workflow
Install components in dependency order: runtime → glyph → font → text → layout → pdf → preview → print → raster → screen. Verify each installation with `inspect` before proceeding.

### Critical Checks
- Never install components already in starting_stock
- Avoid installing unnecessary components
- Confirm prerequisites are met before installation
- Check available_outputs first for reusable components
- Submit only when all requested outputs are confirmed ready

- [workflow-checklist](references/workflow-checklist.md)


## File references/workflow-checklist.md

## Workflow Checklist
- [ ] Confirm required_output matches task requirements
- [ ] Verify all prerequisites for installation
- [ ] Install only components in required_output
- [ ] Use `inspect` to confirm availability before installation
- [ ] Submit only when all requested outputs are ready

## Prerequisite Check Pattern
```python
if not (required_output & available_outputs):
    raise ValueError('Missing prerequisites')
```

