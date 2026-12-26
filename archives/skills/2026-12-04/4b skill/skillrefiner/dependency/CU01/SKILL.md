name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install components in a sequence that satisfies prerequisite dependencies
- Verify each installation produces its named output before proceeding
- Submit only when all requested outputs are explicitly ready
- Components must be installed in an order that respects their dependency hierarchy
- Install the required output after all its dependencies have been installed

## Guardrails
- Always inspect available_outputs before installing any component
- install_preview requires layout_ready and pdf_ready to be present
- Avoid irreversible installations of unneeded components when the required output can be achieved independently