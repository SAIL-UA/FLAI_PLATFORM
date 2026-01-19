# Import dependencies
import json


if __name__ == "__main__":

    # Iterate through all the iterations, appending length to list where iteration # is the index
    iteration = 1
    relationships_per_iteration = []
    while True:
        # Open files
        try:
            with open(f"../outputs/new_rels_filtered_{iteration}.json", 'r', encoding='utf-8') as f:
                new_rels = json.load(f)
        except FileNotFoundError:
            break
        
        # Append length of new relationships to list
        relationships_per_iteration.append(len(new_rels))
        iteration += 1

    # Plot the relationships per iteration
    for i, rels in enumerate(relationships_per_iteration):
        print(f"Iteration {i + 1}: {rels} relationships")

    