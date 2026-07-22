# Camilo Rendon
# April 2, 2026
# This program will show string methods and slicing

def main():
    fruits = ["apple", "banana", "strawberry", "fig"]

    # sometimes users hit the space bar when you don't want them to
    # usually at the beginning of their answer
    name = "  bob    smith  "
    word = "   word   "
    # lets add a variable with odd cases
    my_string = "I love pYthon"


    print(f"This is my_string: {my_string}")
    print(f"This is name: {name}")
    print(f"This is word: {word}")

    # Reminder about indexed positions of lists and slicing
    print(fruits[0])
    print(fruits[-1])
    print(fruits[0:2])

    # Display the first character of the string
    print(my_string[0])
    # last character
    print(my_string[-1])
    # slice love from the string
    print(my_string[2:6])

    # This is the b in banana from the list
    print(fruits[1][0])

    # Count how many items in the list
    print(len(fruits))
    # Count how many characters in the string
    print(len(my_string))

    # methods always have () even if no arguments are passed to it
    # these are some commonly used methods on strings
    # the method upper() converts the entire string in all caps
    # strings are immutable - so no instant change like with lists
    print(my_string)
    print(my_string.upper())
    print(my_string)

    # To save my_string as all caps you could 2 things
    my_string2 = my_string.upper()
    my_string = my_string.upper()

    print()

    print(my_string.lower())  # makes whole thing lower case
    print(my_string.capitalize())  # capitalizes the 1st character only
    print(my_string.title())  # Cap first letter of every word

    print()

    # You can convert before saving
    answer = input("Do you love python? (yes or no)? ").strip().lower()

    # You can convert to lower in a condition - does not store this way though
    #if answer.lower() == "yes":
        #print("Me too")
        #print("This is a lot easier than a bunch of conditions!\n")

    print()
    if answer == "yes":
        print("Me too")
        print("This is a lot easier than a bunch of conditions!\n")

    print()
    
    if answer[0] == "y":
        print("You didn't type a yes but... Me too!")
        print("This is a lot easier than a bunch of conditions!\n")

    print()
    print(word)
    print(word[0])

    print()
    # lstrip will get rid of extra spaces on the left
    print(word.lstrip())
    print(name.lstrip())
    # rstrip will get rid of spaces on the right
    print(word.rstrip())
    print(name.rstrip())
    # strip will get rid of spaces on the left and the right
    print(word.strip())
    print(name.strip())

    # none of the strip methods will get rid of spaces in the middle
    # split allows us to take a string and divide it up into items in a list
    # or into individual variables
    # when nothing is passed to the split at a space

    print()
    # name = "    bob    smith    "
    first_name, last_name = name.split()
    print(first_name)
    print(last_name)
    print(f"Hello {first_name.capitalize()}")

    print()
    # split into a list with two items
    name_list = name.split()
    print(name_list)
    print(f"Hello {name_list[0].capitalize()}")

    print()

    # we can use split with any separator like a comma
    fruits = "apple,orange,banana"
    fruit_list = fruits.split(",")  #you can pass 1 argument to split
    print(fruit_list)
    print()
    var = "Title"

    print("*" * 40)
    print(var)  #this looks odd as it is left aligned by default
    print("*" * 40)

    print()

    # you must pass center argument 1 argument, how many spaces to center it in
    print("*" * 40)
    print(var.center(40))
    print("*" * 40)

    print()

    print("*" * 40)
    print(f"{var.center(40)}")
    print("*" * 40)

    print()
    # ^ means center align
    # < means left align
    # > means right align
    print("*" * 40)
    print(f"{var:^40}")
    print("*" * 40)

    print()

    # you can pass the center method 2 arguments - first is number of spaces,
    # 2nd is a symbol to show on either side
    print(var.center(40,"*"))

    print()

    fun = "I think therefore I am"
    print(fun)
    print(fun.swapcase())  #swaps capitalization
    print(fun.replace("am", "love"))  #replaces a word with a different word
    print(fun)


main()
