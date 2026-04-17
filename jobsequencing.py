# Program to find maximum profit job sequence

class Job:
    def __init__(self, id, dead, profit):
        self.id = id
        self.dead = dead
        self.profit = profit


def printJobScheduling(arr, n):

    # Sort jobs by profit (descending)
    arr.sort(key=lambda x: x.profit, reverse=True)

    result = [0] * n
    slot = [False] * n

    # Iterate through jobs
    for i in range(n):
        for j in range(min(n, arr[i].dead) - 1, -1, -1):
            if slot[j] == False:
                result[j] = i
                slot[j] = True
                break

    # Print result
    for i in range(n):
        if slot[i]:
            print(arr[result[i]].id, end=" ")


# Driver code
n = int(input("Enter number of jobs: "))
arr = []

for i in range(n):
    id, dead, profit = input("Enter id deadline profit: ").split()
    arr.append(Job(id, int(dead), int(profit)))

print("Following is maximum profit sequence of jobs")
printJobScheduling(arr, n)