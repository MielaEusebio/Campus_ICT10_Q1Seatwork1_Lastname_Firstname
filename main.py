#

from pyscript import display, document


first_name = 'Miela V. Eusebio' #string
age = 15 #integer
height = 147.32 #float
list_countries = ['Japan, Singapore, Greece'] #list (fix)
student_type = False #boolean
facts = {'color':'purple', 'car_brand':'Toyota', 'shoe_size':'7', 'best_friend':'Quincy, Aiva, Miishka, Alexa'} #dictionary
fruits = {'Mangosteens', 'Bananas', 'Apples', 'Grapes', 'Oranges'} #set
days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday') #tuple


document.getElementById('heading1').innerHTML= f'<h1> ⋆·˚ ༘ *My Introduction Page⋆·˚ ༘ *</h1>'
document.getElementById('output1').innerHTML= f'<h3>Basic Intro 𝜗𝜚⋆₊˚</h3>'
document.getElementById('output2').innerHTML =f'<br>‣ Lets start with a general introduction to myself! I am <i>{first_name}<i>. I am also {age} years old and {height} tall. The fact that I am a new student is {student_type}.<br><br>'
document.getElementById('output3').innerHTML = f'<h3>My Dreams and Favorites 𝜗𝜚⋆₊˚</h3>'
document.getElementById('output4').innerHTML = f'<br>‣ The countries that I would love to go to are the following: {list_countries} and more. <br><br>‣ My favorite fruits are the following: {fruits}. <br><br>‣ I know days of the week are the following: {days}. <br><br>‣ More information about me are here too: {facts}.<br><br>'



