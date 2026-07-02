def area_of_triangle(breadth : float, height : float):
    return 0.5*breadth * height 

print ( area_of_triangle(34,59))
print ( area_of_triangle(10,10.5))


def full_name( first_name , last_name ):
    full_name =  f'{first_name.title()} {last_name.title()}'
    return full_name

print (full_name("okoye", "Chukwujindum")  )

numbers = [10, 20, 30, 40 , 50]
def sum_numbers(numbers):
    numbers = [10, 20, 30, 40 , 50]
    total = 0
    for num in numbers:
        numbers += num

print (sum_numbers(numbers))

        

        
    




    
