spam = 0
if spam == 10:
    print('eggs')     # start of block
    if spam > 5:
        print('bacon')   #inner block
    else:
        print('ham')    #inner block
    print('spam')     #end of block
print('Done')     #no block, always executes