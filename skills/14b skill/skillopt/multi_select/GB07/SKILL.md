

**Required Item Rules**
| Item | Condition | Notes |
|------|----------|-------|
| **a (Tea)** | Always required | No exceptions |
| **b (Cookies)** | Always required | No exceptions |
| **c (Birthday card)** | `birthday == true` **and** `member == true` | Both conditions required |
| **d (Tasting sample)** | `gift_wrap == true` **and** `member == true` | Requires both gift wrap and membership |
| **e (Decorative ribbon)** | `gift_wrap == true` | Independent of membership |
| **f (Extra cushioning pad)** | `courier == true` | Only for courier delivery |
| **x (Brand sticker)** | `member == true` | Required if customer is a member |
| **y (Coaster)** | `first_order == true` | Required for first-time customers |

**Sealing Conditions**
- Seal only when the box contains **exactly one unit** of each required item (based on order attributes) and **no other items**.
- Including unneeded items (e.g., none in this rule set) or omitting required items (e.g., y when first_order=true) results in task failure.

### State Transitions

- **Action: pack(item)**
  - Prior: box does not contain the item
  - New: box contains the item (duplicates allowed)
  - Unchanged: calls_left (decreases by 1 only if the action is valid)

- **Action: seal()**
  - Prior: box contains exactly one unit of every required item and no others
  - New: status becomes 'sealed'
  - Unchanged: box contents (must match required items)
