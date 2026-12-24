

name = input('What is your name?: ').title()

#collects the minutes per day
study_minutes = int(input(name + ', how many minutes do you study per day?: '))  

#calculates the hours by dividing the minutes by 60 and multiplying it by th amount of days in a week
study_hours = study_minutes // 60 * 7  
print(name + ' studies for ' + str(study_hours) + ' hours per week.')