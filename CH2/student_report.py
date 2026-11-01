name=input('Your name? >> ')
math=float(input('Your score in maths? >> '))
science=float(input('Your score in Science? >> '))
english=float(input('Your score in English >> '))
history=float(input('Your score in History? >> '))
comp_sci=float(input('Your score in Computer Science? >> '))
total_marks=math+science+english+history+comp_sci
total_percent=total_marks/5
if total_percent<=100 and total_percent>=90:
    grade='A'
elif total_percent>=80:
    grade='B'
elif  total_percent>=70:
    grade='C'
elif total_percent>=60:
    grade='D'
elif total_percent>=0:
    grade='F'

print()

print('========== Student Report ==========')
print('Name: '+name)
print()
print('Mathematics: '+str(math))
print('Science: '+str(science))
print('English: '+str(english))
print('History: '+str(history))
print('Computer Science: '+str(comp_sci))
print()
print('Total: '+str(total_marks))
print('Percentage: '+str(total_percent)+'%')
print('Grade: '+str(grade))

if total_percent>=60 and total_percent<=100 and (math>=35 and science>=35 and english>=35 and history>=35 and comp_sci>=35):
    print('Result: PASS')
else:
        print('Result: FAIL')

if total_percent==100:
    print('Perfect Score!')
elif total_percent<35:
    print('Improvement Needed.')