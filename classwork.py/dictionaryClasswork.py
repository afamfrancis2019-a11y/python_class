# Creating dictionaries
Countries = { 'one' : 'France', 'two' : 'Croatia', 'three' : 'Germany', 'four' : 'canada', 'five': 'Portugal'}

#for key , value in Countries.items():
    #print(key , value)
showkey = Countries.keys()
print(list(showkey))


showvalue = Countries.values()
print(list (showvalue))


showItems = Countries.items()
print(list (showItems))


numbers ={ 34, 73, 12, 90, 86, 61}
print(numbers)



Total = sum(numbers)
print(Total)
Average = Total/len(numbers)
print(Average)

