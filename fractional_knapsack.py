class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight


def fractionalKnapsack(sackCapacity, arr, n):
    # Sort items based on profit/weight ratio in descending order
    arr.sort(key=lambda x: x.profit / x.weight, reverse=True)

    curWeight = 0
    finalProfit = 0.0

    for i in range(n):
        if curWeight + arr[i].weight <= sackCapacity:
            curWeight += arr[i].weight
            finalProfit += arr[i].profit
        else:
            remCapacity = sackCapacity - curWeight
            finalProfit += (remCapacity / arr[i].weight) * arr[i].profit
            break

    return finalProfit


# Main Function
if __name__ == "__main__":
    weight = 0

    n = int(input("\nEnter the number of items (n): "))

    arr = []

    for i in range(n):
        profit = int(input(f"\nEnter profit for item {i+1}: "))
        weight_item = int(input(f"Enter weight of item {i+1} : "))
        arr.append(Item(profit, weight_item))

    weight = int(input("Enter the capacity of Knapsack (W): "))

    ans = fractionalKnapsack(weight, arr, n)

    print("The maximum profit is: {:.2f}".format(ans))
