---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Always verify component prerequisites using the inspect tool before installation. Leverage the inspect tool to confirm available_outputs and episode_completed_operations before installing any component. Avoid direct installation without dependency checks. Use inspect to track completed operations and ensure no missing dependencies.

### Key Installation Rules
- Install in this sequence: Runtime → Glyph → Font → Layout → PDF
- Check prerequisites before installation (e.g., Runtime must be installed before Glyph)
- Verify output readiness after each install using `inspect`

### Verification Protocol
- Always inspect available_outputs post-installation
- Reuse existing outputs; do not install already-ready components
- Confirm all required outputs are marked `ready` before submission

### Submission Guidelines
- Submit only when all requested outputs are confirmed ready via `inspect`
- Use `submit_installation` exclusively after final verification
- Wait until `text_ready` appears in available_outputs before submitting
- Do not submit until all dependencies are explicitly met
