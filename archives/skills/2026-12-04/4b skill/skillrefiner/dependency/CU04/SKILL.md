name: component-upgrade

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Install components in the order that leads to the required output
- Use inspect to verify available outputs before installing
- Submit only when all requested outputs are confirmed ready
- Explicitly verify all possible dependencies (including those not explicitly listed in available_outputs) before installation
- Check if the component being installed is explicitly required for the requested outputs
- Install only the components explicitly required for the target output
- Follow the sequence of installations that directly lead to the required_output
- Submit immediately when all requested outputs are confirmed in available_outputs