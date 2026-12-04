class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customerCount = 0

        self.priceMap = {}

        for i in range(len(products)):
            self.priceMap[products[i]] = prices[i]
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customerCount += 1
        subTotal = 0

        for i in range(len(product)):
            subTotal += self.priceMap[product[i]] * amount[i]
        
        if self.customerCount % self.n == 0:
            return subTotal * ((100 - self.discount) / 100)
        else:
            return float(subTotal)
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)