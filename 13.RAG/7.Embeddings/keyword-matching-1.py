'''
Program 1 : Basic keyword matching
'''
document = 'Employees can work remotely' 
keyword ='home'
if keyword.lower() in document.lower():
    print('Keyword found')
else:
    print('Keyword not found')    