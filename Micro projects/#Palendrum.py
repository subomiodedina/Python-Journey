#Palendrum
'''pallendrum = input('Please supply word: ')
pal_list = list(pallendrum)
#print (pal_list)

pal_list_rev = pal_list [::-1]
#print (pal_list_rev)
paired_pal_list = list(zip(pal_list, pal_list_rev))
print (paired_pal_list)
for pal_list, pal_list_rev in paired_pal_list:
    if pal_list == pal_list_rev:
        print ('The Word is a Pallendrum')
    else:
        print ('The Word is not a Pallendrum')
'''






def Palindrome():
    #palindrome
    palindrome = input('Please supply word: ')
    pal_rev = palindrome[::-1]


    if palindrome.lower() == pal_rev.lower():
        print (f'The Word "{palindrome}" is a palindrome')
    else:
        print (f'The Word "{palindrome}" is not a palindrome')

Palindrome()









#pal_list_rev = pal_list [::-1]
#print (pal_list_rev)
#paired_pal_words = (zip(pallendrum, pal_rev))
#print (paired_pal_words)
#for pallendrum, pal_rev in paired_pal_words: