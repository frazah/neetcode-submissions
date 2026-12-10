class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # prezzo minimo visto finora
        minPrice = prices[0]

        # prezzo di oggi - prezzo minimo visto finora(minPrice)
        maxProfit = 0 

        # immaginiamo di vendere quel giorno per ogni prezzo
        for sell in prices:
            # prezzo di vendita - prezzo minimo visto -> aggiorna maxProfit
            maxProfit = max(maxProfit, sell - minPrice) 
            minPrice = min(sell, minPrice)
        
        return maxProfit