

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**
1. **Initial Inspection:** Begin by using the `inspect` tool to determine the current state of available outputs and prerequisites. This ensures awareness of starting stock and existing outputs.
2. **Prerequisite-Driven Processing:** Execute required processing steps in the order dictated by dependencies. For example:
   - If the target is `output:treat_core`, directly run `treat_core` if no prerequisites are missing.
   - If the target requires multiple steps (e.g., `product-luma`), sequence steps like `form_core`, `assemble_unit`, and `finish_work_order` based on observed dependencies.
3. **Final Submission:** After achieving the required outputs, use the appropriate submission tool (`finish_work_order` or `deliver`) to end the work order.

**Applicability:**
- **Valid for:** Work orders with clear target outputs (e.g., `output:form_core`, `product-delivered`) and starting stock that may include pre-existing outputs (e.g., `treated_core`).
- **Avoids:** Skipping prerequisites (e.g., attempting `form_core` without `treated_core`), which leads to failures (observed in R11, R12).

**Unresolved Cases:**
- **Ambiguity in Multi-Step Products:** For complex products (e.g., `product-luma`), the exact sequence of steps may vary based on starting stock (e.g., R05 vs. R18). Further observation is needed to generalize step orderings.
- **Counterexamples:** Failed trajectories (e.g., R18, R19) highlight the need to validate intermediate outputs before submission, but the skill assumes successful processing steps are followed correctly.

**Example Workflow:**
1. `inspect` → Confirm available outputs (e.g., `treated_core`).
2. `form_core` → Produce `form_core` using `treated_core`.
3. `assemble_unit` → Assemble components.
4. `finish_work_order` → Submit final product.

This skill ensures minimal calls by prioritizing required steps and avoiding redundant operations.