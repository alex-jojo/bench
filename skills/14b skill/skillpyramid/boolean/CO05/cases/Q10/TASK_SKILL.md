# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path under the `sdk` directory based on hierarchical conditions: payments module > test suite > generated/v2/models > core.

## Possible Strategies
Evaluate conditions in strict order:  
1. Check for `payments` module (immediately after `sdk/src/` or `sdk/tests/`)  
2. Check for `sdk/tests/` paths not under `payments`  
3. Check for `generated`, `v2`, or `models` directories at any depth  
4. Default to `@example/core` if none apply  

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchy evaluation (payments > test suite > generated/v2/models > core)  
- **CO-co05-h07**: Generated/v2/models override `payments` module when present, even in `sdk/tests/payments/` paths  
- **CO-co05-h16**: `generated`/`models` in `sdk/tests/` paths map to `@example/quality` if `.py` is absent, but `@example/sdk-tooling` if `.py` is present  

## Execution Checklist
1. **Check for `payments` module**:  
   - If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` **unless** `generated`, `v2`, or `models` are present (see below).  

2. **Check for `generated`, `v2`, or `models` directories**:  
   - If any of these directories exist at any depth **and** filename ends with `.py`, assign to `@example/sdk-tooling`.  
   - If any of these directories exist at any depth **but** filename does not end with `.py`, assign to `@example/quality`.  

3. **Check for `sdk/tests/` paths not under `payments`**:  
   - If path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.  

4. **Default to `@example/core`** if none of the above apply.  

## Cautions
- Generated/v2/models directories **override** `payments` module ownership when present.  
- `.py` files with `generated`/`models` directories map to `@example/sdk-tooling`, not `@example/quality`.  
- Ensure strict evaluation order: `payments` > `generated/v2/models` > `test suite` > `core`.  
- Do not consider filename content (e.g., "test_refund.py") beyond `.py` extension.  

Current observations and environment feedback always override this skill.