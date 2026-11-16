"""Information shared by every checkout condition, independent of the store."""

PUBLIC_STRUCTURE = """Shared checkout structure
The six Boolean facts are a = no prior completed order, b = member, c = ordered through the app, d = merchandise subtotal before discounts and excluding shipping is at least CNY 200, e = includes a store-brand item, and f = ordered on Saturday or Sunday.
Every store has three ordered conditions and a default. Apply the first true condition. If none is true, use the default. The four branches map to four distinct listed promotions.
Each fact occurs exactly once across the three conditions. A condition is a single positive fact, or two or three positive facts joined by AND or by OR. The conditions, their order, and the assignment of promotions depend on the store.
When historical feedback is provided, true confirms the submitted promotion for that order. False rules out only that submission for that order."""

PUBLIC_STRUCTURE_ZH = """所有店铺共用的规则结构
六个布尔事实为 a = 此前已完成订单数为零，b = 是会员，c = 通过 App 下单，d = 优惠前且不含运费的商品小计至少为 200 元，e = 含本店自有品牌，f = 在周六或周日下单。
每家店有三条按优先级排列的条件。按顺序取第一条成立的条件；全部不成立时走默认分支。四个分支分别对应四个不同的候选优惠。
六个事实各用一次。每条条件可以是单个事实，或用“且”或“或”连接的两至三个正向事实。具体组合、顺序和对应优惠由各店决定。
如有历史反馈，正确表示确认该订单所提交的优惠，错误只排除该订单当时提交的优惠。"""


def with_public_structure(messages):
    """Preserve the caller's input, including user-only upstream prompts."""
    if messages and messages[0]["role"] == "system":
        first, *rest = messages
        if PUBLIC_STRUCTURE in first["content"]:
            return messages
        return [{**first, "content": first["content"] + "\n\n" + PUBLIC_STRUCTURE}, *rest]
    return [{"role": "system", "content": PUBLIC_STRUCTURE}, *messages]
