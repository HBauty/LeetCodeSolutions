class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.descuento = discount
        self.ctr = 0
        self.n = n
        self.precios = dict(zip(products,prices))
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.ctr += 1
        total = 0
        i=0
        for item in product:
            total += (self.precios[item] * amount[i])
            i+=1
        if(self.ctr == self.n):
            total = total * ((100-self.descuento)/100)
            self.ctr = 0
        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
