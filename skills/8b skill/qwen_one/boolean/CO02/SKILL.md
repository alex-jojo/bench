

The skill is to determine the team based on the directory structure and filename extensions. 

**Skill:**  
If the path starts with `sdk/src/payments/` (condition a), assign to `@example/payments`. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`. If the path includes `generated` (condition c), assign to `@example/sdk-tooling`. If the path includes `models` (condition e) and the filename ends with `.py` (condition f), assign to `@example/core`. Otherwise, default to `@example/core`. 

**Unresolved Alternatives:**  
- The role of `codecs` directories (e.g., H02, H12) and their association with `@example/payments` is unclear.  
- The inclusion of `models` and `.py` files (e.g., H05, H17) sometimes conflicts with the default team.  

**Guidance:**  
Prioritize conditions in the order of `a` > `b` > `c` > `e` > `f`. For paths in `sdk/tests/` with `models` and `.py`, default to `@example/core` unless explicitly labeled otherwise.