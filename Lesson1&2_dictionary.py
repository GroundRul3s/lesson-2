#dict1 = {"name": "simon", "age":11, "city":"manchester"}
#print(dict1)
#dict1 ["country"] = "england"
#print(dict1)
#print(dict1["age"])
#print("hi")
#dict1 ["city"] = "london"
#print(dict1)
#del dict1 ["age"]
#print (dict1)
#print (dict1.keys())
#print(dict1.values())
#print(dict1.items())
#print("name" in dict1)

country = {   }
while True:
    print ("1. Insert")
    print ("2. Display all countries")
    print ("3. Display all capitals")
    print ("4. Get capitals")
    print ("5. Delete")
    c = input ("Enter your choice:")
    if c == "1":
        ic = input ("Enter a Country: ").upper()
        icc = input ("Enter a Capital: ").upper()
        country [ic] = icc
    elif c == "2":
        print(country.keys())
    elif c == "3":
        print(country.values())
    elif c == "4":
        sp = input ("Choose a Country that you want to veiw: ").upper()
        print(country[sp])
        print(country.get(sp))
    elif c == "5":
        deel = input ("Enter a country that you want to delete:  ").upper()
        del country [deel]
    else:
        print ("Choose a valid option.")
        break