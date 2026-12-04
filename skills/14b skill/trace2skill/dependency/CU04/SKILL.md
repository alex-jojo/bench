---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer and apply dependency chains, resource conservation, and verification steps from work-order histories. Follow the public task/tool interface while prioritizing required outputs, validating each installation, and submitting immediately upon final output readiness.


## Dependency-Ordered Installation
- Follow standardized sequence: Runtime → Glyph → Font → Text → Layout → PDF → Export to respect implicit prerequisites and avoid image voiding.
- Use `inspect` after each installation to confirm availability in available_outputs.

## Resource Conservation
- Evaluate required_output first, then install only components necessary to achieve it.
- Skip redundant components unless explicitly required by dependencies.

## Verification-Driven Progression
- Confirm each installation's success through available_outputs before proceeding.
- Use `inspect` to validate progress and avoid wasted work units.

## Immediate Submission
- Submit the work order as soon as required outputs are achieved to minimize unnecessary calls.

## Workflow Checklist
- [ ] Confirm required outputs match starting_stock and task description
- [ ] Use `inspect` after each step to verify progress
- [ ] Submit immediately when target is achieved (no extra installations)
- [ ] Avoid installing components with unmet prerequisites
