# def area_of_triangle(L,W,D):
#     area = L*W*D/2
#     print(area)

# area_of_triangle(10,10,12)

# def area_of_triangle(L,W,D):
#     return L*W*D/2
    
# area=area_of_triangle(5,6,7)
# print(area)

def share_candies(candies_to_add):
    candy = []
    for i in candies_to_add:
        if i %2== 0:
            candy.append(i)
    total_even = 0
    for i in candy:
        total_even = i + total_even
    shared_amount = total_even//2
    return shared_amount,candy

candies_to_add = input("Input numbers of amounts of candy taken when trick or treating: ")
candies_to_add = list(map(int,candies_to_add.split()))

total,totalcandy = share_candies(candies_to_add)

print(f"Even candies{totalcandy}")
print(f"Shared amount: {total}")