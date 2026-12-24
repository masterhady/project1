def sum(a, b):
    return a + b

print(sum(1, 2))

def sum_list(list):
    return sum(list)

print(sum_list([1, 2, 3, 4, 5]))

def sum_list_recursive(list):
    if len(list) == 0:
        return 0
    return list[0] + sum_list_recursive(list[1:])

print(sum_list_recursive([1, 2, 3, 4, 5]))          


    // git commit --> DOne 
    // git stash --> 
    // git pull 
    // git stash pop 