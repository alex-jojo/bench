component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Dependency-first installation**: Install Runtime → Glyph → Font → Text components first to establish foundational prerequisites (Cluster 2/3). Verify all required outputs are present before submission.
2. **Target-output prioritization**: Install components that directly produce requested outputs (e.g., install_font → font_ready) immediately if prerequisites are met (Cluster 1). If dependencies exist, follow the validated sequence: runtime → glyph → font → layout → [target_component] (Cluster 0).
3. **Prerequisite validation**: Before installing any component, inspect available_outputs to confirm all component-specific prerequisites (e.g., layout_ready, text_ready for export) are fulfilled (Clusters 101/102).
4. **Completion check**: Halt processing if required_output is already achieved; do not install unnecessary components (Cluster 100).

### Guardrails
- **Export installation**: Verify layout_ready and text_ready are installed before attempting export_installation.
- **Dependency inspection**: Always inspect available_outputs against component-specific prerequisites before installation attempts.
- **No partial success**: If required_output is complete, stop installing additional components to prevent unmet prerequisites (Cluster 100).

### Validation
- Submit only when all requested outputs are present in available_outputs.
- Installation attempts cost work units; avoid irreversible failures by validating prerequisites first.