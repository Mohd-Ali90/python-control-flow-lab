# exercise-1
def check_letter():
    letter = input('Enter a letter: ').lower()
    if letter in ['a','e','i','o','u']:
        print('The letter is a vowel')
    elif letter in ['q','w','r','t','y','p','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']:
        print('The letter is a consonant')
    else:print('Error!')
check_letter()

# exercise-2
def check_voting_eligibility():
    age= int(input('Please enter your age: '))
    if age > 18:
        print('You are eligible to vote')
    elif age in range(1,17):
     print('You are not eligible to vote')
    elif age == 0 or age < 0:
     print('Please enter a valid age')
check_voting_eligibility()

# exercise-3

def calculate_dog_years():
   dogs_age=int(input('Please enter the dogs age: ' ))
   if dogs_age in range(1,3):
      dogs_age=(dogs_age * 10)
      print('That is' + str(dogs_age) + ' in dog years')
   elif dogs_age > 2:
      dogs_age = ((dogs_age -2) * 7) + 20
      print('That is ' + str(dogs_age) + ' in dog years')
   elif dogs_age == 0 or dogs_age < 0:
      print('Please enter a valid age')
calculate_dog_years()

#exercise-4
def weather_advice():
   cold = input('Is it cold? y/n? ').strip().lower()
   raining = input('Is it raining? y/n? ').strip().lower()
   if cold == 'y':
      is_cold = True
   elif cold=='n':
      is_cold = False
   if raining=='y':
      is_raining=True
   elif raining=='n':
      is_raining=False

   if is_cold and is_raining:
    print('Wear a waterproof coat')

   if is_cold and not is_raining:
    print('Wear a warm coat')

   if not is_cold and is_raining:
    print('Carry an umbrella')

   if not is_cold and not is_raining:
    print('Wear light clothing')

weather_advice()

#exercise-5
def determine_season():
 month = input('Enter the month(as 3 charecters): ').lower()
 day= int(input('Enter the day(number): '))
 if  month in ['jan','feb'] or month =='mar' and day in range(1,20) or month=='dec' and day in range(21,32):
     print(str(day) + ' ' + month + ' is in the season Winter')
 elif month in ['apr','may'] or month =='mar' and day in range(20,32) or month=='jun' and day in range(1,21):
      print(str(day) + ' ' + month + ' is in the season Spring')
 elif month in ['aug','sep'] or month =='jun' and day in range(21,22) or month=='sep' and day in range(1,22):
      print(str(day) + ' ' + month + ' is in the season Summer')
 elif month in ['oct','nov'] or month =='sep' and day in range(22,32) or month=='dec' and day in range(1,21):
            print(str(day) + ' ' + month + ' is in the season Fall')
determine_season()
         
    