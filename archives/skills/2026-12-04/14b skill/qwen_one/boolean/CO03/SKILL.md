

### Skill for Team Assignment Based on File Path

**Rule:**  
If the path contains **`generated`** and **`models`** in **`tests`** directories, assign **`@example/core`**.  
If the path contains **`generated`** and **`codecs`** in **`tests`** directories, assign **`@example/sdk-tooling`**.  
If the path contains **`custom`** in **`src`** or **`tests`** directories, assign **`@example/quality`**.  
If the path contains **`generated`** and **`models`** in **`src`** directories, assign **`@example/payments`**.  
If the path contains **`generated`** and **`codecs`** in **`src`** directories, assign **`@example/payments`**.  

**Default:**  
Assign **`@example/core`** if none of the above conditions apply.

---

### Supporting Trajectory IDs:
- **`@example/core`**:  
  - `H10` (tests/payments/generated/models)  
  - `H14` (src/payments/generated/models, though feedback was incorrect for submitted label)  

- **`@example/sdk-tooling`**:  
  - `H11` (tests/payments/custom/models)  
  - `H19` (tests/payments/generated/codecs)  

- **`@example/quality`**:  
  - `H02` (src/payments/custom/codecs)  
  - `H03` (tests/payments/custom/codecs)  
  - `H07` (src/orders/custom/models)  
  - `H15` (tests/orders/custom/codecs)  

- **`@example/payments`**:  
  - `H08` (src/payments/generated/models)  
  - `H16` (src/orders/generated/codecs)  

---

### Unresolved Alternatives:
- **`@example/payments`** in **`src`** directories with **`generated`** and **`codecs`** (e.g., `H16`) may conflict with the assumption that `payments` is the only module for this label.  
- **`@example/quality`** in **`src`** directories with **`custom`** may not distinguish between `payments` and other modules.  

**Note:** The rules prioritize directory structure and keywords (`generated`, `custom`, `models`, `codecs`) over module names (`payments`, `orders`) unless explicitly tied to the label.