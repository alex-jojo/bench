---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Processing rules
1. Install components in dependency-respecting sequence: [runtime_ready → glyph_ready → font_ready → text_ready → raster_ready → screen_ready]
2. Reuse supplied and previously installed outputs to minimize calls
3. Submit only when all requested outputs are explicitly ready
4. Inspect available_outputs before each installation step
5. Verify required_prerequisites exist in available_outputs before installation
6. Prioritize required_output component installation first

## Guardrails
- Do not install components not explicitly required by the task
- Always check available_outputs for prerequisite components
- Avoid installing components with unmet dependencies
- Submit immediately when required_output is produced
- Follow validated installation sequences when dependencies exist
- Inspect available_outputs to identify inferred dependencies
- Do not assume independent component installations without verification
- Prevent image voiding by ensuring all prerequisites are met
- Avoid unnecessary component installations
- Submit only when all requested outputs are explicitly confirmed as ready
