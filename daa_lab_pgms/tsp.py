from itertools import permutations

def cc(path,matrix):
    
    return sum( matrix[path[i]][path[i+1]]  for i in range(len(path) - 1) ) + matrix[path[-1]][path[0]]

def tsp(): 
    
    n = int(input("Enter number of cities: ")) 
    
    matrix = [list(map(int, input(f"Enter distances from city {i} (space-separated): ").split())) for i in range(n)] 
    
    best_path = min(permutations(range(n)), key=lambda perm: cc(perm,matrix))
    
    min_cost = cc(best_path, matrix) 
    
    return best_path, min_cost

best_path, min_cost = tsp()

print(f"Best Path: {best_path}\nMinimum Cost: {min_cost}")


