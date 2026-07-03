from bot.client import client

try:
    account = client.futures_account()

    print("✅ Connected Successfully!")
    print()

    print("Account Type :", account["feeTier"])
    print("Can Trade    :", account["canTrade"])
    print("Can Deposit  :", account["canDeposit"])
    print("Can Withdraw :", account["canWithdraw"])

except Exception as e:
    print("❌ Connection Failed")
    print(e)