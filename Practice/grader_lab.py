#Ask for a score (a whole number from 0 to 100) and print the corresponding grade.

score = int(input('Please enter your score (a whole number from 0 to 100): ').strip())

if score > 100 or score < 0:    #If score is greater than 100 or less than 0, print invalid score.
    print ('Invalid score. Please enter a whole number between 0 and 100.')

elif score >= 70:    #If score is greater than or equal to 70, print grade A.
    print ('Your grade is A.')
elif score >= 60:    #If score is greater than or equal to 60, print grade B.
    print ('Your grade is B.')
elif score >= 50:    #If score is greater than or equal to 50, print grade C.
    print ('Your grade is C.')
else:    #If score is less than or equal to 49, print grade F.
    print ('Your grade is F.')