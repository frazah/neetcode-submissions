class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        maxProfit = 0 #prezzo di oggi - prezzo minimo vistofinora(minPrice)
        minPrice = prices[0] # prezzo minimo visto finora
        
        #immaginiamo di vendere quel giorno per ogni prezzo
        for sell in prices:
            #prezzo di vendita - prezzo minimo visto -> aggiorna maxProfit
            maxProfit = max(maxProfit, sell - minPrice) 
            minPrice = min(sell, minPrice)
        
        return maxProfit