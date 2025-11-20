friends = ["Kevin", "Karen", "Jim"]
print(friends[0])       

print(friends[0:2])     

friends[2] = "Jake"
print(friends[2])       

#Lists with functions
lucky_numbers = [4, 8, 15, 16, 23, 42]
friends = ["Kevin", "Karen", "Jim", "Oscar", "Tim"]

friends.extend(lucky_numbers)

friends.append("Creed")

friends.insert(1, "Kelly")

friends.remove("Jim")

friends.clear()

friends.pop()

print(friends.index("Kevin"))

friends.sort()

friends.reverse()

friends2 = friends.copy()



