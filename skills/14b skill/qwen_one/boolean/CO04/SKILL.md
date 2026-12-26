

### Skill: Determine Team Ownership Based on Path Structure

**Rule:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign to **@example/payments**.  
Otherwise, if the path starts with `sdk/tests/` (condition **b**) and the file is a test file (ends with `.test.ts` or `.test.py`), assign to **@example/quality**.  
If the path contains any directory component `generated`, `models`, or `v2` (conditions **c**, **e**, **d**), assign to **@example/sdk-tooling**.  
Default to **@example/core** if none of the above apply.

**Key Exceptions & Nuances:**  
- Paths under `sdk/src/payments/` with `generated`, `models`, or `v2` may override to **@example/sdk-tooling** (e.g., H07).  
- Test files in `sdk/tests/` (non-payments) are typically **@example/quality** (H03, H13), while non-test files in `sdk/tests/` with `generated`, `models`, or `v2` are **@example/sdk-tooling** (H06, H19).  
- Files in `sdk/src/` (non-payments) with `generated`, `models`, or `v2` are **@example/sdk-tooling** (H17, H18).  

**Unresolved Ambiguities:**  
- The interaction between `generated`, `models`, or `v2` in `sdk/src/payments/` and team assignment is inconsistent (H07 vs H09).  
- File extensions (`.py` vs `.test.ts`) may influence team labels in `sdk/tests/` (H03 vs H06), but this is not explicitly codified in the rules.  

**Supporting Trajectory IDs:**  
- H03 (quality in tests/orders with `.test.ts`), H05 (payments in tests/payments), H06 (sdk-tooling in tests/orders with `.py` and `generated`), H07 (conflict in src/payments with `generated`), H09 (payments in tests/payments with `generated`).