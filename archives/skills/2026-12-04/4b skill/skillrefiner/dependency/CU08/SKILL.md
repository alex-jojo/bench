```markdown
---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install components in an order that ensures all prerequisites are met before the required_output (with required_output as the last installed component)
- Install the component whose 'produces' field matches the required_output exactly
- Install components in sequence: runtime → glyph → font → text → screen
- Submit immediately when the required_output is achieved through a single-component installation
- Use 'inspect' before any installation to verify all required components are available in available_outputs
- Submit immediately after installing the component that produces the required_output
```