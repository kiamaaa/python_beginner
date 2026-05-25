fathers_age = 35
mothers_age = 30
ages_sum =(fathers_age + mothers_age)
if fathers_age > mothers_age:
    print("Father is older than mother")
elif fathers_age == mothers_age:
    print("Father and mother are of the same age")
else:
    print("Mother is older than father")    
product_ages =(fathers_age * mothers_age)    

print(f"The sum of their ages is {ages_sum}")
print(f"The product of their ages is {product_ages}")
