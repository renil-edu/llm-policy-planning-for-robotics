#ping_pong()", "dancing()", "rearrangement()", "set_up_plates()

# import ast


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

out_text = "['dancing()', 'set_up_plates()']" #TODO: change this to files later
ok_text = "['dancing()', 'rearrangement()']"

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
out_terms = [term.strip(" '") for term in out_text.strip("[]").split(", ")]
ok_terms = [term.strip(" '") for term in ok_text.strip("[]").split(", ")]
# get similarity
# get similarity
total_similarity_score = 0
total_ok_score = 0

for i in range(len(ok_terms)):
    out_term = out_terms[i]
    ok_term = ok_terms[i]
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

    

