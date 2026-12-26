---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. ALWAYS inspect available_outputs before installation to verify prerequisites and component readiness
2. Prioritize components directly related to the required_output (e.g., layout_ready before PDF)
3. Only install components explicitly needed for the target output
4. Check `available_outputs` to confirm component readiness and avoid redundant installations
5. Follow dependency order from `episode_completed_operations` when inferring installation sequence
6. Use `submit_installation` only when all requested outputs are ready

### Workflow Steps
1. Install components in dependency order: runtime → glyph → font → text → layout → pdf
2. Verify available_outputs immediately after each install to confirm success and prevent redundant steps
3. Submit only when all requested outputs (e.g., print_ready) are confirmed ready via inspection

### Dependency Order
Install components in the sequence: runtime → glyph → font → text → layout → pdf to ensure prerequisite components are available.

### Verification Steps
After each installation, use the available_outputs list to confirm success. Validate `inspect` results before installing any component.

### Submission Criteria
Submit the work order only when all requested outputs are marked ready in available_outputs.

### Error Prevention
- Never install components not explicitly required for the task
- If required_output is not present, install it first
- Use inspect to verify state before installation

### Consequences
- Failed submission after required output = premature termination
- Unnecessary installations = failed attempts and resource waste
