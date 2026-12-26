

**Required Item Rules**
- `pack(a)` is required **always**.
- `pack(b)` is required **always**.
- `pack(c)` is required **only if** `birthday` is true.
- `pack(d)` is required **only if** both `first_order` and `gift_wrap` are true.
- `pack(e)` is required **only if** both `gift_wrap` and `courier` are true.
- `pack(f)` is required **only if** `courier` is true.
- `pack(x)`, `pack(y)` are **never** required.

**Sealing Condition**
`seal()` must be called **only when** the box contains exactly one unit each of:
- `a` (Tea)
- `b` (Cookies)
- `c` (if `birthday` is true)
- `d` (if both `first_order` and `gift_wrap` are true)
- `e` (if both `gift_wrap` and `courier` are true)
- `f` (if `courier` is true)
**and no other items**.

**Exclusion Rules**
- Including any item not covered by the above conditions results in an invalid box (extra_items failure).

**Reward Logic**
- First successful pack of a required item earns 1 point.
- First pack of an unneeded item, extra copies, or sealing earns 0.
