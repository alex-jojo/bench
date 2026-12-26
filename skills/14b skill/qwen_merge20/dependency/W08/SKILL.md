

# Skill: Optimize Work Order Execution for Target Output

## Application Procedure

1. **Inspect Starting Stock**: Use `inspect` to confirm available outputs and completed operations from `starting_stock`. If the target output is already present (e.g., `output:treat_core`), submit directly via `finish_work_order` (Section 2.1).

2. **Determine Target Dependencies**:
   - **Direct Output Targets**:
     - For `output:activate_joint`, execute `activate_joint` directly if no prior processing is required (Section 2.2).
     - For `output:shape_joint`, ensure `output:activate_joint` is available (Section 2.3).
   - **Intermediate Output Targets**:
     - `output:form_core` requires `output:treat_core` (Section 2.4).
     - `output:assemble_unit` requires `output:form_core` and `output:shape_joint` (Section 2.5), but may also need `output:calibrate_bench` in some contexts (Section 2.6).
     - `output:calibrate_bench` requires `output:assemble_unit` (Section 2.7).

3. **Product Assembly and Delivery**:
   - For `product-nova`, execute: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` (Section 2.8).
   - For delivery, complete: `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` (Section 2.9), then submit via `deliver`.

4. **Verify Completion**: Use `inspect` to confirm all required outputs are available before submission. Submit via `finish_work_order` for local targets or `deliver` for product delivery.

---

## Conditional Rules

### 2.1 Direct Submission from Starting Stock
- If the target output (e.g., `output:treat_core`) is explicitly listed in `starting_stock`, skip processing and submit via `finish_work_order` (Section 2.1).

### 2.2 Direct Activation for Joint Output
- If the target is `output:activate_joint` and `available_outputs` is empty, execute `activate_joint` directly (Section 2.2).

### 2.3 Shaped Joint Prerequisites
- To produce `output:shape_joint`, ensure `output:activate_joint` is present (Section 2.3). If `shape_joint` fails, consider `output:activate_joint` as a missing prerequisite (Section 2.12).

### 2.4 Form Core Dependency
- `form_core` requires `output:treat_core` (Section 2.11). If `treat_core` is missing, execute it first (Section 2.4).

### 2.5 Assemble Unit Requirements
- `assemble_unit` requires `output:form_core` and `output:shape_joint` (Section 2.5). In some contexts, it may also require `output:calibrate_bench` (Section 2.14).

### 2.6 Calibrate Bench Dependency
- `calibrate_bench` requires `output:assemble_unit` (Section 2.15). Execute `assemble_unit` before calibration.

### 2.7 Product-Nova Sequence
- For `product-nova`, execute: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` (Section 2.7). Missing outputs (e.g., `output:package_unit`) may cause rejection (Section 2.18).

### 2.8 Delivery Workflow
- Delivery requires: `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` (Section 2.8). `package_unit` is mandatory for delivery (Section 2.19).

---

## Unresolved Cases

### 2.9 Assemble Unit Prerequisites
- **Conflict**: `assemble_unit` may require `output:calibrate_bench` (Section 2.14) or not (Section 2.5). Context-specific testing is needed.

### 2.10 Tune Unit Dependencies
- **Uncertainty**: `tune_unit` may require `output:calibrate_bench` or other untested steps (Section 2.16). No evidence confirms the exact prerequisites.

### 2.11 Form Core vs. Treat Core
- **Ambiguity**: While `form_core` requires `output:treat_core` (Section 2.11), `treat_core` can be standalone (Section 2.1). No evidence rules out reverse dependencies.

### 2.12 Shape Joint Prerequisites
- **Unresolved**: `shape_joint` may require `output:activate_joint` (Section 2.3) or other untested steps (Section 2.12). Failure without `output:activate_joint` suggests a missing prerequisite.

### 2.13 Package Unit Role
- **Uncertainty**: While `package_unit` is required for delivery (Section 2.19), its role in product-nova workflows (Section 2.18) remains untested.

---

## Constraints and Notes

- **Reprocessing**: Repeating a completed operation (e.g., `treat_core`) scrapps the workpiece (Section 2.1, 2.20).
- **Resource Efficiency**: Minimize calls by reusing `starting_stock` outputs (Section 2.1) and avoiding redundant steps (Section 2.18).
- **Submission Tools**: Use `finish_work_order` for local targets (e.g., `output:treat_core`) and `deliver` for product delivery (Section 2.8, 2.19).

This skill balances observed dependencies with unresolved cases, ensuring minimal steps while preserving context-specific rules.