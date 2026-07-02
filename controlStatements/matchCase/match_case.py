month = 'january'

match month:
    case 'january' :
        print('January is good')
    case 'feburary':
        print('Val month')
    case 'match':
        print('Ramandan Month')
    case 'april':
        print('Easter month')
    case 'may':
        print('ucl final')
    case 'june':
        print('nothing')
    case 'july':
        print('summer break starts')
    case 'august':
        print('summer break ends')
    case 'september':
        print('school resumes')
    case 'october':
        print('independence month')
    case 'november':
        print('birthday month')
    case 'december':
        print('christmas')
    case _:
        print('Enter a month of the year')

friend = 'joshua'

match friend.lower().strip():
    case 'joshua':
        print('joshua loves basketball')
    case 'timi':
        print('timi loves women')
    case 'nifemi':
        print('hates his babe')
    case 'rapheal':
        print('is a mad man')
    case 'abbey':
        print('has money like madd')
    case _:
        print('Enter a friends name')

         
