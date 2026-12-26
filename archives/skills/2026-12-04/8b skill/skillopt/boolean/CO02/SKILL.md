

## Condition Evaluation Order
Evaluate conditions in this priority: (c OR d OR e) > a > b. Check for directory components matching 'generated', 'v2', or 'models' at any depth first, then check if the directory after 'sdk/src/' or 'sdk/tests/' is 'payments', and finally check if path starts with 'sdk/tests'.

## Directory Matching Rules
- For conditions c/d/e: Match any directory component at any depth
- For condition a: Only check the immediate directory after 'sdk/src/' or 'sdk/tests/'
- Ignore filename extensions and business purpose for directory analysis

If any directory component is exactly `models` or `v2`, select @example/sdk-tooling.

If the path starts with `sdk/tests/`, select @example/quality.
