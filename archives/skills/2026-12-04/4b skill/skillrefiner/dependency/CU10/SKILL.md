name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core Rules
1. Install only the component directly specified in the required_output (e.g., install_export for export_ready) as the critical step, even when other components are installed, as long as the required_output is achieved through this installation.
2. Components must be installed in the order specified by their dependency hierarchy, ensuring all prerequisites are installed before attempting installation of dependent components.
3. Before any installation attempt, explicitly inspect available_outputs to confirm all prerequisites are present using the 'inspect' tool.

## Guardrails
- Do not attempt installation without verifying prerequisites via 'inspect'
- Do not install redundant components when the required_output is already achievable
- Submit only when all requested outputs are explicitly confirmed as ready