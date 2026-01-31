ls=list(map(int, input().split()))
n=int(input())
for i in range(len(ls)):
    if ls[i]==n:
        print(f"Element {n} found at index {i}")
        exit()
else:
    print("Element not found")