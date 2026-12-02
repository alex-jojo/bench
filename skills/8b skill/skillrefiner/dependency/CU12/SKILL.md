component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core rules
1. **Dependency-first installation**: Install Runtime as the first step, followed by Glyph, Font, and Text components in sequence. Verify all prerequisites are available before installing higher-level components (e.g., Layout, Export, Preview). 
2. **Direct output installation**: If installing a component produces the required output (e.g., install_font → font_ready), install it explicitly. However, confirm all dependencies for this component are already available.
3. **Prerequisite verification**: Before installing any component with dependencies (e.g., PDF, Preview, Screen), explicitly check available_outputs to ensure required components (e.g., Layout, Text, Export) are present.
4. **Sequential readiness**: Only submit when all requested outputs are confirmed available via inspection. Avoid parallel installation attempts without verifying sequential dependencies.

## Guardrails
- Never install components without first inspecting available_outputs for required dependencies.
- Do not assume components like Font/Glyph are sufficient for downstream installations without verifying their prerequisites.
- Submission is final; ensure all outputs are explicitly ready before executing.