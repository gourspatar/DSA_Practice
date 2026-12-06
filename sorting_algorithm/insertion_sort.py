# Remember these 3 things

# 1. Pick: Take one element from the unsorted part.
# 2. Compare: Compare it with the elements on its left.
# 3. Insert: Shift bigger elements right and place your element in the correct position.

# gonna start naming the variables as they are  to get a clear understanding . . . . . .

# There are 2 approaches to this --


#  - - -- - -- Shifting --- - - -- -
# generally uses less assigments than swapping ..

numbers = [5, 3, 4, 1, 2]

for current_index in range(1, len(numbers)):

    current_number = numbers[current_index]

    previous_index = current_index - 1

    while previous_index >= 0 and numbers[previous_index] > current_number:

        numbers[previous_index + 1] = numbers[previous_index]

        previous_index -= 1

    numbers[previous_index + 1] = current_number

print(numbers)

#  -- - -- - -- -- - swapping -- --- -  -- - - -
# generally uses more assignments than shiftinng

numbers = [5, 3, 4, 1, 2]

for current_index in range(1, len(numbers)):

    previous_index = current_index

    while previous_index > 0 and numbers[previous_index - 1] > numbers[previous_index]:

        numbers[previous_index - 1], numbers[previous_index] = (
            numbers[previous_index],
            numbers[previous_index - 1],
        )

        previous_index -= 1

print(numbers)
