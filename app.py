class FarmerProfile:
    def __init__(self, name, farm_size, mushroom_types, stock):
        self.name = name
        self.farm_size = farm_size
        self.mushroom_types = mushroom_types
        self.stock = stock

    def display_profile(self):
        print(f"Farmer: {self.name}")
        print(f"Farm Size: {self.farm_size} acres")
        print(f"Mushroom Types: {', '.join(self.mushroom_types)}")
        print(f"Available Stock: {self.stock} kg")


class HarvestLog:
    def __init__(self):
        self.harvests = []

    def log_harvest(self, quantity):
        self.harvests.append(quantity)
        print(f"Logged harvest: {quantity} kg")


class MarketPosting:
    def __init__(self, stock):
        self.stock = stock

    def post_mushrooms(self):
        print(f"Mushrooms available for sale: {self.stock} kg")

    def order_mushrooms(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            print(f"Ordered {quantity} kg mushrooms. {self.stock} kg left in stock.")
        else:
            print("Not enough mushrooms in stock!")


class CommunityTips:
    def display_tip(self):
        print("Tip: Keep mushroom logs moist for optimal harvest.")


class IncomeVisualization:
    def __init__(self):
        self.income_records = []

    def record_income(self, amount):
        self.income_records.append(amount)
        print(f"Recorded income: ${amount}")

    def weekly_trend(self):
        print(f"Weekly income trend: {self.income_records}")


# Example workflow
if __name__ == '__main__':
    # 1. Login/Profile
    farmer = FarmerProfile("Alice", 10, ["Oyster", "Button"], 100)
    farmer.display_profile()
    
    # 2. Harvest Logging
    harvest_log = HarvestLog()
    harvest_log.log_harvest(30)
    harvest_log.log_harvest(20)
    
    # 3. Market Posting
    market = MarketPosting(farmer.stock)
    market.post_mushrooms()
    market.order_mushrooms(50)
    
    # 4. Community Tips
    tips = CommunityTips()
    tips.display_tip()
    
    # 6. Income Tracking & Visualization
    income = IncomeVisualization()
    income.record_income(250)
    income.record_income(300)
    income.weekly_trend()
