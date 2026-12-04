class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        splited_sent = sentence.split()
        discount = 1 - (discount / 100)
        for i in range(len(splited_sent)):
            price_str = splited_sent[i]
            if price_str[0] == '$' and price_str[1:].isdigit():
                price = int(price_str[1:]) * discount
                splited_sent[i] = '$' + f'{price:.2f}'
        return ' '.join(splited_sent)