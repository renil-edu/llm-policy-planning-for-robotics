#ping_pong()", "dancing()", "rearrangement()", "set_up_plates()
#python src/similarity_test.py out/test_task.out out/test_task.ok  

# import ast
from math import sqrt
import sys

# check cmd line args format correct
if len(sys.argv) != 3:
    print("Usage: python similarity_test.py <out_file> <ok_file>")
    sys.exit(1)

out_file = sys.argv[1]
ok_file = sys.argv[2]


# out_text = "['dancing()', 'rearrangement()']" #this is for debug
# ok_text = "['dancing()', 'rearrangement()', 'set_up_plates()']" #this is for debug

# read output file
with open(out_file, "r") as f:
    out_text = f.read().strip()

# read ok file
with open(ok_file, "r") as f:
    ok_text = f.read().strip()


# Now continue with the rest of your script...



api = ["ping_pong()", "dancing()", "rearrangement()", "set_up_plates()"]

similarity_matrix = [[1] * len(api) for _ in range(len(api))]
similarity_matrix[0][1] = similarity_matrix[1][0] = 0.5  # ping_pong() <-> dancing()
similarity_matrix[0][2] = similarity_matrix[2][0] = 0.1  # ping_pong() <-> rearrangement()
similarity_matrix[0][3] = similarity_matrix[3][0] = 0.1  # ping_pong() <-> set_up_plates()
similarity_matrix[1][2] = similarity_matrix[2][1] = 0.1  # dancing() <-> rearrangement()
similarity_matrix[1][3] = similarity_matrix[3][1] = 0.1  # dancing() <-> set_up_plates()
similarity_matrix[2][3] = similarity_matrix[3][2] = 0.8  # rearrangement() <-> set_up_plates()

#print the similarity matrix
for row in similarity_matrix:
    print(row)


#grab word count

# split this text and compare each item out vs ok and add the similiarity score between the terms (add -1 if it doesn't exist)

out_count = {item: 0 for item in api}
ok_count = {item: 0 for item in api}

#count
for item in api:
    out_count[item] = out_text.count(item)
    ok_count[item] = ok_text.count(item)

#print
print("out counts:")
for item, count in out_count.items():
    print(f"{item}: {count}")
print("\nok counts:")
for item, count in ok_count.items():
    print(f"{item}: {count}")



# get exact count differences
exact_difference = 0
tot_ok_ins = 0

for i in range(len(api)):
    out_num = out_count[api[i]]
    ok_num = ok_count[api[i]]
    difference_count = abs(out_num - ok_num)
    exact_difference += difference_count
    tot_ok_ins += ok_num


# parse line by line and total similiarty differences
out_terms = [term.strip(" '") for term in out_text.strip("[]").split(", ") if term.strip(" '") in api]
ok_terms = [term.strip(" '") for term in ok_text.strip("[]").split(", ") if term.strip(" '") in api]


#similarity stuff
total_similarity_score = 0
total_ok_score = 0

for out_term, ok_term in zip(out_terms, ok_terms):
    if out_term in api and ok_term in api:
        out_index = api.index(out_term)
        ok_index = api.index(ok_term)
        similarity_score = similarity_matrix[out_index][ok_index]
    else:
        similarity_score = -1
    total_similarity_score += similarity_score
    total_ok_score += similarity_matrix[ok_index][ok_index]
    #print(f"comparing '{out_term}' and '{ok_term}', marginalized similarty: {similarity_score}") #debug



standardized_similarity_score = total_similarity_score / total_ok_score



# print all scores

print("\nexact count differences: ", exact_difference)

print("similarity score cumalative: ", total_similarity_score)

print("standardized score: ", standardized_similarity_score)

# cosine similiarty ??

def dot_product(vector1, vector2):
    return sum(x * y for x, y in zip(vector1, vector2))

def magnitude(vector):
    return sqrt(sum(x ** 2 for x in vector))

#convert to vector
ok_vector = [ok_count[item] for item in api]
output_vector = [out_count[item] for item in api]

dot_product_value = dot_product(ok_vector, output_vector)

ok_magnitude = magnitude(ok_vector)
output_magnitude = magnitude(output_vector)

#calc cosign similairty
if ok_magnitude != 0 and output_magnitude != 0:
    cosine_similarity = dot_product_value / (ok_magnitude * output_magnitude)
else:
    cosine_similarity = 0  #if mag(v)=0, just put 0

print("cosine similiarty:", cosine_similarity)




