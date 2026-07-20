import pandas as pd

price_data=pd.read_csv("Nat_Gas (1).csv")
price_data["Dates"]=pd.to_datetime(price_data["Dates"], format="%m/%d/%y")
price_dict=dict(zip(price_data["Dates"],price_data["Prices"]))

def price_storage_contract(injection_dates,withdrawal_dates,volumes,max_storage,injection_rate,withdrawal_rate,storage_cost_per_month,injection_cost,withdrawal_cost):
    inventory=0
    value=0
    for inj,wd,vol in zip(injection_dates,withdrawal_dates,volumes):
        inj=pd.to_datetime(inj)
        wd=pd.to_datetime(wd)
        buy=price_dict[inj]
        sell=price_dict[wd]
        if vol>injection_rate: raise ValueError("Injection rate exceeded")
        if vol>withdrawal_rate: raise ValueError("Withdrawal rate exceeded")
        if inventory+vol>max_storage: raise ValueError("Max storage exceeded")
        months=(wd.year-inj.year)*12+(wd.month-inj.month)
        value+=(sell-buy)*vol-months*storage_cost_per_month-injection_cost-withdrawal_cost
    return value

print(price_storage_contract(["2020-10-31"],["2021-03-31"],[500000],1000000,500000,500000,1000,10000,10000))
