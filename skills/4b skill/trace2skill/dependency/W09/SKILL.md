---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Key checks:
- Always inspect available_outputs before processing
- Verify all required outputs from target/acceptance rules
- Track dependencies explicitly
- Wait for inspection results before critical steps like form_core

Prerequisite verification workflow:
1. Inspect available_outputs after each step
2. Confirm all required outputs are present
3. Check target's required_output against completed operations
4. Avoid processing until all dependencies are explicitly met

### Dependency Check Protocol
- Always confirm prerequisite outputs exist before executing a tool
- Use `inspect` to verify available_outputs after each processing step
- Follow tool dependency order as defined in acceptance rules

### Processing Order Rules
- Execute calibration only after completing all preparatory operations (assemble_unit, activate_joint, form_core)
- Process tools in order of their dependencies as dictated by acceptance rules

### Key Workflow Principles
1. **Verify Inputs First**: Before executing any processing tool, check available_outputs to confirm all required inputs are present.
2. **Stick to Tool Specifications**: Only use inputs explicitly stated in the tool's description. Do not infer additional prerequisites.
3. **Reuse Initial Stock**: Leverage outputs from the initial stock when they match required inputs for later steps.
4. **Check Prerequisites**: For tools like tune_unit, ensure all required outputs (e.g., treat_core) are available before execution.
5. **Follow Acceptance Rules**: For product/delivery orders, complete all operations in the acceptance rule before submission.

Follow this sequence: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Verify starting stock contains treated_core, formed_core, and assembly_station. Inspect after each operation to confirm outputs match acceptance rules. Do not skip steps or reorder operations.

## Workflow Sequence
Process tools in dependency order: calibrate_bench → form_core → treat_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit. This ensures all prerequisites are resolved before packaging.

## Verification Checklist
- [ ] Inspect available_outputs against target acceptance rules
- [ ] Confirm all required outputs are present
- [ ] Avoid skipping steps explicitly required by acceptance criteria
- [ ] Verify no redundant processing of starting_stock items
- [ ] Align processing steps with acceptance rule requirements
