from random import choice , choices

### choice method returns an item
students = ['Paul', 'Peter', 'James','Ruth', 'Sarah','Mariah']
leader = choice(students)
print(f'The president is {leader}')

### choice returns a list a new items
students = ['Paul', 'Peter', 'James','Matt','Sarah']
new_stu_list = choices(students , weights=[20,5, 1, 1,3], k=10)
print(new_stu_list)


### sample returns a list of new items
students = ['Paul', 'Peter','James', 'Matt','Sarah','Kola']
sample_list = sample(new_stu_list , k=40)
print(sample_list)
