message = 'Congratulations'
### String Transformation
print(message.capitalize())
print(message.upper())
print(message.lower())

userName = 'JoHsOn aDeyEmi'
print (userName.title())
print(userName.swapcase())

### String Manipulation
app_version = 'my_0app_Ver_0'
new_ver = app_version.replace('0 ', '1' , 1)
print(new_ver)
app_version = '123my_0app_Ver_0'
new_str = app_version.removeprefix('123')
print(new_str)
app_version = 'my_0app_Ver_0xyz'
new_str = app_version.removesuffix('xyz')
print(new_str)
app_str2 = ' ,'.join('_2026')
print(app_str2)

### String Search
my_music = 'my_music.mp3'
print(my_music.startswith('45my'))
print(my_music.endswith('mp3'))
print(my_music.find('_'))
print(my_music.find('m' , 6))
print(my_music.find('m' , 1 , 5))
print(my_music.index('_'))
print(my_music.index('m' , 6))
print(my_music.index('m' , 1 , 5))
str_data = "  Hello World      "
print(str_data.strip())
print(str_data.lstrip())
print(str_data.rstrip())
data = '123a22bcd229087'
print(data.strip('123'))

print(data.count('2'))
print(data.count('2' , 7))
print(data.count('2', 3, 9))

print(data.center(4 , '*'))