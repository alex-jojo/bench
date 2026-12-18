# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on the shared condition-evaluation-priority logic, with specific handling for urgent requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if the sender explicitly requests urgent action (f) 
2. If not, check for service failure (a) and business impact (b) 
3. If not, check for deadline (d) or no workaround (c) 
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **mx-mx03-h03**: Explicit urgent requests (f) override other conditions and should be assigned P0
- **condition-evaluation-priority**: Standard condition order (a → (b ∧ c) ∨ d → e ∨ f) with P0-P3 mapping
- **mx-email-priority-assessment**: Delegates to standardized condition-evaluation-priority skill

## Execution Checklist
1. **Check for urgent request (f)**: "This is urgent. Please act immediately..." → **True**
   - If true, assign **P0** (override all other conditions)
2. **Check service failure (a)**: "Internal processing service is running normally" → **False**
3. **Check business impact (b)**: "Customer's work is proceeding normally" → **False**
4. **Check deadline (d)**: "No agreed delivery date" → **False**
5. **Check executive sender (e)**: "Project Specialist" → **False**
6. **Check no workaround (c)**: "Workaround is available" → **False**

## Cautions
- Conditions must be evaluated in strict order (a → (b ∧ c) ∨ d → e ∨ f)
- Urgent requests (f) override all other conditions and should be assigned P0
- Deadline (d) and urgent request (f) co-occurrence requires explicit policy handling (P1 override)

Current observations and environment feedback always override this skill.