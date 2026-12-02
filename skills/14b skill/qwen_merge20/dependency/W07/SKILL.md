

```markdown
# Unified Skill: Task Execution for W07 Work Order

## Application Procedure

1. **Identify Target Output**  
   Determine the requested deliverable (e.g., `output:form_core`, `product-nova`, `deliver`) from the work order.

2. **Check Starting Stock**  
   Use `inspect` to verify available outputs from `starting_stock`. Confirm which prerequisites are already met.

3. **Sequence Processing Steps**  
   Execute required operations in the correct order, ensuring all prerequisites are completed before invoking a tool. Reuse outputs when possible.

4. **Validate Completion**  
   Use `inspect` to confirm all required outputs are available and no prerequisites are missing for the target.

5. **Submit via Appropriate Tool**  
   - Use `finish_work_order` for local orders (e.g., `output:form_core`).  
   - Use `deliver` for product delivery after all acceptance rules are satisfied.

---

## Conditional Rules

### Required Sequences for Specific Outputs

| Target Output         | Required Sequence (Prerequisites)                                                                 | Notes                                                                 |
|-----------------------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| `output:treat_core`   | Directly invoke `treat_core` (no prerequisites).                                                  | No prior steps needed if starting_stock is unprocessed.             |
| `output:form_core`    | `treat_core` → `form_core` (if not in starting_stock).                                           | `form_core` may require untested prerequisites (e.g., `calibrate_bench`). |
| `output:activate_joint` | Directly invoke `activate_joint` (no prerequisites).                                              | No prior steps needed if starting_stock is unprocessed.             |
| `output:shape_joint`  | `activate_joint` (must be in starting_stock or completed).                                      | Fails without `activate_joint` (R12).                               |
| `output:assemble_unit`| `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`                 | Fails if any step is missing (R05, R13).                            |
| `output:calibrate_bench`| `shape_joint` → `assemble_unit` → `calibrate_bench`                                           | Fails if `shape_joint` or `assemble_unit` are missing (R06).       |
| `product-nova`        | `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit`                               | `form_core` and `treat_core` may be pre-existing (R07).             |
| `deliver`             | `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`   | Fails without `package_unit` (R20).                                 |

---

## Unresolved Cases

1. **Ambiguous Prerequisites**  
   - `form_core` may require untested prerequisites (e.g., `calibrate_bench`, `treat_core`) beyond what is observed (R11).  
   - `tune_unit` and `package_unit` may depend on unobserved dependencies (e.g., `assemble_unit` or `calibrate_bench`) not explicitly tested (R16, R17).

2. **Sequence Flexibility**  
   - Reordering independent operations (e.g., `calibrate_bench` before `tune_unit`) may be valid but untested (R08, R10).  
   - Whether `treat_core` can substitute for `form_core` in some contexts remains unconfirmed (R02, R08).

3. **Starting Stock Dependencies**  
   - Pre-existing outputs (e.g., `output:activate_joint`, `output:treat_core`) may or may not bypass certain steps (R04, R07).  
   - No evidence confirms if `form_core` is universally required for all `output:form_core` targets (R02).

---

## Constraints and Evidence

- **Single-Use Processing**: Repeating a completed operation scrapps the workpiece (R11, R12).  
- **Submission Rules**:  
  - `finish_work_order` is used for local orders (e.g., `output:form_core`).  
  - `deliver` is used for product delivery after all acceptance rules are met (R20).  
- **Resource Management**: Minimize calls and work units. Use `inspect` to avoid redundant steps (R02, R04).  
- **Irreversible Failures**: Missing prerequisites during critical steps (e.g., `shape_joint` without `activate_joint`) permanently end the order (R12, R16).

---

## Final Notes

This skill synthesizes observed dependencies but does not claim universal applicability. Unresolved cases (e.g., prerequisites for `form_core`, sequence flexibility) require further testing. Always prioritize `inspect` before submission to confirm all prerequisites are met.
```