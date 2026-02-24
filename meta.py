price = 6700
coins = (1000, 500, 200, 100)
change = 10000 - price
print(f"the price of your item is {price} shillings, and your change is {change} shillings.")
print("Here's the change that uses the fewest coins:")
coin1000, coin500, coin200, coin100 = 0, 0, 0,0
coin1000 = change // coins[0]
change %= coins[0]
coin500 = change // coins[1]
change %= coins[1]
coin200 = change // coins[2]
change %= coins[2]
coin100 = change // coins[3]
print(f"1000 shillings: {coin1000}")
print(f"500 shillings: {coin500}")
print(f"200 shillings: {coin200}")
print(f"100 shillings: {coin100}")
