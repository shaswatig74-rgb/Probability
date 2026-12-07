# Activity 1 - Union of Sets
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

union = set1.union(set2)

total_guests = list(union)

print('Total guests to the party are:'. len(total_guests))
print('Guest List:', total_guests)

# Activity 2 - Intersection of Sets
intersection = set1.intersection(set2)

total_guests2 = list(intersection)

print('Total guests to the party are:', len(total_guests2))
print('Guest List:', total_guests2)

# Activity 3 - Addition Rule of Sets
def prob_a_or_b(a, b, all_possible_outcomes):
    prob_a = len(a)/len(all_possible_outcomes)

    prob_b = len(b)/len(all_possible_outcomes)
    
    inter = a.intersection(b)

    prob_inter = len(inter)/len(all_possible_outcomes)

    return(prob_a + prob_b - prob_inter)

evens = {2,4,6}
greater_than_two = {3,4,5,6}
all_possible_rolls = {1,2,3,4,5,6}

print('Probability of Getting an even numberpr a number greater than 2')
print(prob_a_or_b(evens, greater_than_two, all_possible_rolls))
