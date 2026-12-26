

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Core Treatment and Formation**  
- **Target:** `output:treat_core` or `output:form_core`  
  - **Prerequisite:** `treat_core` must be produced first (via `treat_core` tool) before `form_core` can be generated (via `form_core` tool).  
  - **Action:** If `treat_core` is not in starting_stock, run `treat_core`. Then run `form_core` if required.  

**Rule 2: Joint Activation and Shaping**  
- **Target:** `output:activate_joint` or `output:shape_joint`  
  - **Prerequisite:** `form_core` and `treat_core` must be present (via Rule 1).  
  - **Action:** Run `activate_joint` (requires `form_core`). Then run `shape_joint` (requires `activate_joint`).  

**Rule 3: Assembly and Packaging for Product Delivery**  
- **Target:** `product-solis`, `product-luma`, or `delivered`  
  - **Prerequisites:**  
    - `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit` (if not in starting_stock).  
    - `assemble_unit` (requires `shape_joint` and `activate_joint`).  
    - `package_unit` (requires `assemble_unit`).  
  - **Action:**  
    1. Ensure `calibrate_bench` and `tune_unit` are present (run if missing).  
    2. Run `activate_joint` → `shape_joint` → `assemble_unit` → `package_unit` in sequence.  
    3. Submit via `deliver` (for product delivery) or `finish_work_order` (for specific outputs).  

**Unresolved Cases:**  
- **Product Acceptance Rules:** The exact acceptance conditions for `product-solis`/`product-luma` are not explicitly defined in the trajectories. Submissions may fail (`publication_rejected`) if additional hidden prerequisites (e.g., calibration, tuning) are unmet, even if core steps are completed.  
- **Independent Operations:** Some tools (e.g., `calibrate_bench`, `tune_unit`) may be optional if already present in starting_stock, but their absence can block product delivery (as in R11, R12).  

**Observations from Trajectories:**  
- Direct outputs (`treat_core`, `form_core`) require only their specific tool.  
- Product delivery requires a chain of operations (`activate_joint` → `shape_joint` → `assemble_unit` → `package_unit`) plus `calibrate_bench` and `tune_unit`.  
- Repeating operations with missing prerequisites (e.g., `form_core` without `treat_core`) causes irreversible failure.  

**Summary:**  
Always verify prerequisites via `inspect`, process in dependency order, and submit only when all required outputs are present. For products, ensure `calibrate_bench`/`tune_unit` are available, and follow the activation → shaping → assembly → packaging sequence.