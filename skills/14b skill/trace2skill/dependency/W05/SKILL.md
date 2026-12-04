---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Prioritize direct output targeting when dependencies are absent, verify outputs after critical processing steps, and use finish_work_order for local targets. Systematically identify prerequisites, optimize resource usage, and leverage existing outputs from starting_stock.


## Best Practices

### 1. Inspection-First Protocol
Always begin with the `inspect` tool to verify starting_stock contents and completed operations. This prevents redundant processing and aligns with reuse rules.

### 2. Direct Target Fulfillment
Focus processing steps on the output named in the target (e.g., "output:shape_joint"). Execute only necessary steps; avoid unrelated intermediates unless dependencies require them.

### 3. Prerequisite Validation
- Use `inspect` before executing any tool to confirm required inputs are available in `available_outputs`
- Explicitly verify each tool's input requirements from its description
- Reorder processing steps to satisfy dependencies before executing target tools
- Check starting_stock and available_outputs to skip redundant steps

### 4. Dependency Mapping & Execution Order
- Create a dependency graph from tool descriptions: `form_core` → requires `treat_core`; `assemble_unit` → requires `shape_joint` + `activate_joint`
- Prioritize operations directly tied to the target output
- Follow required sequences: `form_core` → `treat_core` → `assemble_unit` → `tune_unit` → `package_unit`
- Avoid irrelevant steps unless critical for deliverable

### 5. Verification After Critical Steps
After executing `form_core`, `treat_core`, or `assemble_unit`, use `inspect` to confirm output availability before proceeding.

### 6. Submission Tool Selection
- Use `finish_work_order` for local outputs (single named outputs)
- Use `deliver` only when all product acceptance rules are satisfied (e.g., `output:form_core`, `output:treat_core`, `output:assemble_unit`, `output:package_unit`, `output:tune_unit` for product-vela)

### 7. Resource Efficiency
- Complete only the minimal required steps (e.g., 4 processing steps + 1 submission)
- Leverage pre-existing outputs from starting_stock (e.g., `output:activate_joint`) whenever possible
- Avoid redundant or exploratory actions that waste work units or calls

### 8. Validation Checkpoints
- [ ] Confirm starting_stock via inspection before first action
- [ ] Verify target output presence before submission
- [ ] Ensure no redundant operations in processing sequence
- [ ] Use correct submission tool based on target type (local vs. product)

### 9. Processing Strategy Checklist
1. **Stock First**: Confirm starting_stock contains required components
2. **Sequence Matters**: Execute operations in dependency order
3. **Final Validation**: Use `inspect` to verify all delivery requirements before submission
