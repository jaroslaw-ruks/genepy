FLAVORS = [
    "Banana",
    "Chocolate",
    "Lemon",
    "Pistachio",
    "Raspberry",
    "Strawberry",
    "Vanilla",
]

FLAVOR_NUMBER=len(FLAVORS)
for index, flavor_a in enumerate(FLAVORS):
    for flavor_b_index in range(index+1,FLAVOR_NUMBER,1):
    	print("%s, %s" %(flavor_a, FLAVORS[flavor_b_index]))