

```markdown
# Synthesized Skill: Product Assembly and Delivery Workflow for W06

## Application Procedure
1. **Inspect Starting Stock**  
   - Check `starting_stock` for pre-existing outputs (e.g., `output:activate_joint`, `output:treat_core`).  
   - Confirm required target (e.g., `product-vela`, `output:assemble_unit`, `deliver`).  

2. **Process Required Outputs in Order**  
   - **Core Preparation**  
     - If `output:treat_core` is not in starting_stock, run `treat_core` → `form_core`.  
     - If `output:form_core` is missing, execute `form_core` (requires `treat_core` or pre-existing `output:treat_core`).  
   - **Joint Processing**  
     - Run `shape_joint` (requires `form_core` or `output:form_core`).  
     - Run `activate_joint` (no prerequisites if starting_stock is empty).  
   - **Assembly and Calibration**  
     - Execute `assemble_unit` (requires `form_core`, `shape_joint`, and `activate_joint`).  
     - Run `calibrate_bench` (independent, but may be required for downstream steps).  
   - **Finalization**  
     - Execute `tune_unit` (requires `assemble_unit`).  
     - Run `package_unit` (requires `assemble_unit` and `tune_unit`).  

3. **Verify Acceptance Rules**  
   - For **local orders** (e.g., `output:form_core`): Submit via `finish_work_order` once target output is available.  
   - For **product delivery** (e.g., `product-vela`): Ensure all required outputs (`output:shape_joint`, `output:calibrate_bench`, `output:activate_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present. Submit via `deliver`.  

4. **Submit and End**  
   - Use `finish_work_order` for local targets or `deliver` for product delivery.  
   - Avoid repeating operations (scraps workpiece).  

---

## Conditional Rules

| **Condition** | **Action** | **Evidence** |
|---------------|------------|--------------|
| `output:treat_core` in starting_stock | Skip `treat_core` | R01, R02 |
| `output:form_core` missing | Run `form_core` (requires `treat_core`) | R02, R11 |
| `shape_joint` requires `form_core` | Execute `form_core` first | R12, R18 |
| `assemble_unit` requires `form_core`, `shape_joint`, `activate_joint` | Complete all three before `assemble_unit` | R05, R13 |
| `tune_unit` requires `assemble_unit` | Run `assemble_unit` first | R16, R17 |
| `package_unit` requires `assemble_unit` and `tune_unit` | Complete both before `package_unit` | R18 |
| `deliver` requires all 6 outputs (`shape_joint`, `calibrate_bench`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) | Validate all are present | R08, R20 |

---

## Unresolved Cases

1. **Calibration Dependency**  
   - Is `calibrate_bench` required for `assemble_unit` or `tune_unit`?  
   - *Evidence*: R06 shows `calibrate_bench` is required for `product-vela`, but R14–R15 suggest it may be optional for other targets.  

2. **Order Flexibility**  
   - Can `calibrate_bench` be run before `assemble_unit`?  
   - *Evidence*: R06 allows reordering, but R14–R15 imply dependencies may vary.  

3. **Redundant Steps**  
   - Are `treat_core` and `form_core` always required, or can they be skipped if `output:treat_core` is present?  
   - *Evidence*: R01 shows `treat_core` alone suffices for some targets, but R11–R12 suggest dependencies may exist.  

4. **Missing Prerequisites**  
   - What untested prerequisites are required for `shape_joint` (e.g., `calibrate_bench` or `tune_unit`)?  
   - *Evidence*: R12, R17, R18 indicate missing prerequisites, but their identity is unresolved.  

---

## Constraints

- **Single-Use Processing**: Repeating a completed operation (e.g., re-running `form_core`) scrapps the workpiece.  
- **Resource Cost**: Each step consumes 1 work unit (total 6 units for full delivery).  
- **Submission Rules**:  
  - `finish_work_order` validates local targets (e.g., `output:form_core`).  
  - `deliver` validates product delivery (requires all 6 outputs).  

---

## Notes

- This skill applies to **W06** based on observed dependencies. Generalization to other instances may require revalidation.  
- Always inspect `available_outputs` and `episode_completed_operations` to confirm prerequisites.  
- Test alternative sequences (e.g., `calibrate_bench` before `assemble_unit`) if untested dependencies arise.
```