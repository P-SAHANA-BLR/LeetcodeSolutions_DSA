class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_multiplier = (100 - discount) / 100.0
        self.count = 0
        # Map product ID to its price for O(1) lookup
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        
        # Calculate the subtotal
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        # Apply discount to every nth customer
        if self.count % self.n == 0:
            return subtotal * self.discount_multiplier
            
        return float(subtotal)
