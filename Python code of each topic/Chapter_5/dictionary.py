info = {
    "name": "Ashutosh",
    "from": "Nepal",
    "marks": [99,97,96]
}
print(info)                  #print the given dictionary
print(info["name"])

#dictionary methods:

print(info.items())
info.update({"from":"Kathmandu", "gender":"male"})
print(info)     # the update methods of dictionary update the given keys with required value if keys is
                # present in the given dictionary. if the keys is not available for eg. Key'gender' is
                # not available in the dictionary it will make a new key name gender
print(info.values())     #give all the value of the dictionary


#there are many dictionary methods available .....