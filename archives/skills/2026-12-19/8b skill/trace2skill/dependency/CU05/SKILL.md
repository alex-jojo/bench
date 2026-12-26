---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Workflow Steps
1. **Verify required output completeness**: Confirm all requested outputs (e.g., `layout_ready`, `font_ready`) are installed before proceeding.
2. **Prerequisite validation**: Check available_outputs for dependencies (e.g., `text_ready` for `pdf_ready`) using the inspect tool.
3. **Minimal installation**: Install only components explicitly needed for the target output. Avoid unrelated components like `export_ready` or `preview_ready`.
4. **Post-installation inspection**: After each installation, validate the produced output (e.g., `pdf_ready`) is in available_outputs.
5. **Immediate submission**: Once required outputs are achieved, submit immediately to prevent resource waste and dependency conflicts.

## Dependency Verification Checklist
1. Always check available_outputs and starting_stock before installation
2. Cross-reference installed components with target requirements
3. Maintain a running list of installed components
4. Confirm all prerequisites are met before using installation tools
5. Never submit until all requested outputs are explicitly verified

## Key Strategies
- **Prioritize Required Output**: Install only components directly needed for target outputs (e.g., `export_ready`). Use `inspect` to verify missing components before installation.
- **Sequential Prerequisite Installation**: Install components in dependency order even if not strictly required, avoiding image voidance. Example: Install `text_ready` before `layout_ready` if dependencies exist.
- **Efficient Resource Management**: Reserve work units for critical installations. Never install without confirming available units. Use `inspect` after each step to track remaining resources.

## Best Practices
### Install Prerequisites First
Always verify dependency relationships from starting_stock and install foundational components (e.g., Runtime, Glyph, Font) before dependent components.

### Install Only Necessary Components
Use the required_output to determine exact components needed. Avoid installing components not directly required for the target output. Confirm all prerequisites are satisfied before installation.

### Submit Immediately Upon Completion
Once all requested outputs are ready, submit the work order immediately to preserve remaining work units and avoid delays.

### Sequential Installation Order
Follow dependency-resolved installation sequence: Export → Text → Font → Glyph → Layout → Raster → Screen. Verify available_outputs after each installation.

### Progressive Verification
After each install, check available_outputs to confirm new outputs and avoid redundant steps. Maintain work unit efficiency by avoiding premature submission.

### Resource Management
Track remaining work units and calls to ensure submission timing. Never install components if work units would drop below zero.

## Critical Warnings
- Installing unrelated components causes irreversible errors
- Do not install after achieving the target output
- Always confirm prerequisites are met before using work units
- Submission ends the order permanently
