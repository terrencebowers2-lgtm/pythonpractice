is_male = True

if is_male:
    print("You are a male")
else:
    print("You are not a male")

#Ex:2 using or
is_male = True
is_tall = False

if is_male or is_tall:
    print("You are a male or tall or both")
else:
    print("You are not male nor tall")

#Ex.3 using and
is_male = False
is_tall = False

if is_male and is_tall:
    print("You are a tall male")
else:
    print("You are either not male or not tall or both")


#Ex.4 using elif
is_male = True
is_tall = False

if is_male and is_tall:
    print("You are a tall male")
elif is_male and not is_tall:
    print("You are a short male")
elif not is_male and is_tall:
    print("You are not male but tall")
else:
    print("You are not male and not tall")
