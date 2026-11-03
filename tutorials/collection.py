## LIST 


collection = ["omafu", "jireh","victor","eboh", 1,2,3,4,True,False]

# print(collection)

# boyjireh = collection.pop(1)

# print(collection)
# print(boyjireh)

# collection.insert(3, "jireh")

# print(collection)


# for item in collection:

#     print(item)

# for num in range(len(collection)):

#     print(num)


# def Guest_Manager():
#     """Manages the guest registration, VIP additions, and security removals."""

#     guest_list = []
#     for i in range(1, 4):

#         name = input(f"Guest {i} Enter your Name: ")
#         guest_list.append(name)

#     guest_list.insert(0, "VIP_Sherlock")
#     guest_list.append("Unwanted_Guest")
#     print(guest_list)

#     guest_list.remove("Unwanted_Guest")

#     removed_guest = guest_list.pop()

#     print(f"Sorry, {removed_guest}, the venue is full.")

#     print(guest_list)

# def main():

#     Guest_Manager()

# if __name__ == "__main__":
#     main()



#SET
# clean = {"apple",}

# list_a = {"apple", "banana", "cherry", "mango", "orange"}

# list_b = {"banana", "orange", "kiwi", "pineapple"}

# list_c = {"beans", "soup", "kiwi", "akpo"}

# clean.update(list_a, list_b)

# print(clean)


# print(list_a | list_b | list_c)
# print(list_a ^ list_b ^ list_c)
# print(list_a & list_b & list_c)
# print(list_a - list_b - list_c)


# friday_party = {"Alex", "Ben", "Chloe", "Dan"}
# saturday_party = {"Ben", "Chloe", "Emma", "Fred"}
# sunday_party = {"Dan", "Emma", "George"}

# odd_guests = friday_party ^ saturday_party ^ sunday_party

# friday_and_saturday = friday_party & saturday_party


# print("Odd guests:", odd_guests)
# print("Friday & Saturday guests:", friday_and_saturday)




def get_guest_metrics(*parties):
    """
    Analyzes any number of guest lists using set operations.
    Returns sorted lists of odd-party guests and Friday/Saturday intersections.
    """
    if not parties:
        return [], []

    # Task 1: Dynamically chain the ^ operator across all passed sets
    odd_guests_set = parties[0]
    # Your code here (Loop or reduce to apply ^ to all remaining parties)

    print(odd_guests_set)

    # Task 1: Dynamically chain the ^ operator across all passed sets
    odd_guests_set = parties[0]
    for party in parties[1:]:
        odd_guests_set = odd_guests_set ^ party
    
    # Task 2: Intersect the first two party sets (Friday and Saturday)
    # Hint: Ensure at least two parties exist before intersecting parties[0] and parties[1]
    friday_and_saturday_set = parties[0] & parties[1]

    # Return sorted lists so the output is always alphabetical
    return sorted(list(odd_guests_set)), sorted(list(friday_and_saturday_set))


def main():
    friday_party = {"Alex", "Ben", "Chloe", "Dan"}
    saturday_party = {"Ben", "Chloe", "Emma", "Fred"}
    sunday_party = {"Dan", "Emma", "George"}

    odd_guests, friday_and_saturday = get_guest_metrics(friday_party, saturday_party, sunday_party)

    print("Odd guests:", odd_guests)
    print("Friday & Saturday guests:", friday_and_saturday)

if __name__ == "__main__":
    main()