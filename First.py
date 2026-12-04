import math

def day1():

    ###list example - ordered, changeable, allows dupes
    list = ["this", "is", "my", "list", "1", True]
    print(list)

    ###dictionary example - key/val pairs, ordered, changeable, no dupe keys 
    dict = {
        'game1': 'mountain obby',
        'game2': 'bee',
        'game3': 'celeb',
        'game4': 'cats'
    }
    print(dict)

    ####tuple example - ordered, unchangeable, allows dupes
    tup = ("values", "cant", "be", "edited", False, 19.27)
    print(tup)

    ###set example - unordered, change via .add/.discard, no dupes
    set = {2, 7, 'goat', True, 'bobux'}
    print(set)

    #Type function to get type
    print(type([1,2,3]))
    print(type(dict))
  
    #Euclidean distance excercise
    p1 = 2
    p2 = 3
    q1 = 8
    q2 = 10

    dist = math.sqrt(pow(p1-q1, 2) + pow(p2-q2, 2))
    print(dist)


day1()