

### Skill for Determining File Ownership in the Repository

**Guidance:**  
Use the following rules to determine the team responsible for a file based on its path:

1. **Generated Codecs in `src` (Payments/SDK-Tooling):**  
   - If the path includes `generated` and `codecs` **and** the file is `.py`, and it is under `sdk/src/`, assign to **`@example/payments`**.  
   - If the path includes `generated` and `codecs` **and** the file is `.py`, and it is under `sdk/tests/`, assign to **`@example/sdk-tooling`**.

2. **Generated Models in `src` (Payments/Core):**  
   - If the path includes `generated` and `models` **and** the file is `.py`, and it is under `sdk/src/`, assign to **`@example/payments`**.  
   - If the path includes `generated` and `models` **and** the file is `.py`, and it is under `sdk/tests/`, assign to **`@example/core`**.

3. **Custom Code (Quality):**  
   - If the path includes `custom` **and** does not include `generated`, `v2`, or `models`, assign to **`@example/quality`**.

4. **Default (Core):**  
   - If none of the above conditions apply, assign to **`@example/core`**.

---

### Unresolved Alternatives and Exceptions  
- **`@example/payments` may be assigned to non-payments modules** (e.g., `orders`) if the path includes `generated` and `codecs` in `src` (e.g., H16).  
- **`@example/quality` may be incorrect** for `.py` files in `custom` directories (e.g., H04).  
- **`@example/core` may not apply** to `generated/models` in `tests` (e.g., H10), but this rule is less consistent.  

**Supporting Trajectory IDs:**  
- H08, H09, H16, H19, H10, H11, H02, H03, H04, H12, H15.