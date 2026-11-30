class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.i=1
        self.price_map = dict(zip(products, prices)) # once  , Time , Spcae : O(n)
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        # Product Keys , Prices Values 
        # d={}
        # for i in range(len(self.products)) :  # We build Every Time 
        #     d[self.products[i]]=self.prices[i] 

        subtotal=0
        for j in range(len(product)) :  # Time : O(m) , space : O(1)
            subtotal += (amount[j] * self.price_map[product[j]])
        
        if self.i==self.n : # Discount applies 
            total = subtotal * (100 - self.discount) /100 
            self.i=1
            return total 
            
        self.i+=1
        return subtotal 
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)