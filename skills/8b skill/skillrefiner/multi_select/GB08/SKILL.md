## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Core Rules
- Always include 'a' (Tea) and 'b' (Cookies) as foundational items
- Include 'c' (Birthday card) **only** when birthday is true
- Include 'f' (Extra cushioning pad) **only** when courier is true
- Include 'e' (Decorative ribbon) **only** when gift_wrap is true
- Exclude all other items unless their specific conditions (e.g., member, first_order) are explicitly met

### Guardrails
- Never include 'd' (Tasting sample), 'x' (Brand sticker), or 'y' (Coaster) without verifying their required attributes
- Verify all conditions for conditional items before packing