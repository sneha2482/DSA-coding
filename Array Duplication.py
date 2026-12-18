arr = [1,2,3,2,5]
seen = set()
has_duplicate = False

for num in arr:
    if num in seen:
       has_duplicate = True
       break
    seen.add(num)
print(has_duplicate)
