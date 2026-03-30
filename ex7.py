##########################
# Name: Yehuda Yamin
# ID: 325066975
# Assignment: ex7
##########################

import csv

# Global BST root
ownerRoot = None


########################
# 0) Read from CSV -> HOENN_DATA
########################


def read_hoenn_csv(filename):
    data_list = []
    with open(filename, mode='r', encoding='utf-8') as f:
        reader = csv.reader(f, delimiter=',')  # Use comma as the delimiter
        first_row = True
        for row in reader:
            # It's the header row (like ID,Name,Type,HP,Attack,Can Evolve), skip it
            if first_row:
                first_row = False
                continue

            # row => [ID, Name, Type, HP, Attack, Can Evolve]
            if not row or not row[0].strip():
                break  # Empty or invalid row => stop
            d = {
                "ID": int(row[0]),
                "Name": str(row[1]),
                "Type": str(row[2]),
                "HP": int(row[3]),
                "Attack": int(row[4]),
                "Can Evolve": str(row[5]).upper()
            }
            data_list.append(d)
    return data_list


HOENN_DATA = read_hoenn_csv("hoenn_pokedex.csv")


########################
# 1) Helper Functions
########################

def read_int_safe(prompt):
    while True:
        # As long as the user don't enter number(include negative) he stays in the loop
        num = input(prompt).strip()
        # Check no minus at the end then verify it's a valid number
        if not num.endswith('-') and num.replace('-', '', 1).strip().isdigit():
            return int(num)
        print("Invalid input.")


def get_poke_dict_by_id(poke_id):
    # Search for the Pokémon id in the csv file and return copy of it
    for pokemon in HOENN_DATA:
        if pokemon['ID'] == poke_id:
            return pokemon.copy()
    return None


def get_poke_dict_by_name(name):
    # Search for the Pokémon name in the csv file and return copy of it
    for pokemon in HOENN_DATA:
        if pokemon['Name'].lower() == name.lower():
            return pokemon.copy()
    return None


def display_pokemon_list(poke_list):
    # Show all Pokémon in the list with their stats
    if not poke_list:
        print("There are no Pokemons in this Pokedex that match the criteria.")
        return
    for pokemon in poke_list:
        print(f"ID: {pokemon['ID']}, Name: {pokemon['Name']}, Type: {pokemon['Type']}, HP: {pokemon['HP']},"
              f" Attack: {pokemon['Attack']}, Can Evolve: {pokemon['Can Evolve']}")


########################
# 2) BST (By Owner Name)
########################

def create_owner_node(owner_name):
    while True:
        # Pick starter pokemon
        print("Choose your starter Pokemon:")
        print("1) Treecko")
        print("2) Torchic")
        print("3) Mudkip")
        choice = read_int_safe("Your choice: ")
        if choice not in [1, 2, 3]:
            print("Invalid input.")
            continue

        if choice == 1:
            pokemon = get_poke_dict_by_name("Treecko")
        elif choice == 2:
            pokemon = get_poke_dict_by_name("Torchic")
        else:
            pokemon = get_poke_dict_by_name("Mudkip")

        node = {
            # Create new trainer node with their starter pick
            'name': owner_name,
            'pokedex': [pokemon],
            'left': None,
            'right': None
        }
        print(f"New Pokedex created for {owner_name} with starter {pokemon['Name']}.")
        return node


def insert_owner_bst(root, new_node):
    # Add new trainer to the binary search tree
    if not root:
        return new_node

    if new_node['name'].lower() < root['name'].lower():
        root['left'] = insert_owner_bst(root['left'], new_node)
    elif new_node['name'].lower() > root['name'].lower():
        root['right'] = insert_owner_bst(root['right'], new_node)

    return root


def find_owner_bst(root, owner_name):
    # Find a trainer in the BST by their name
    if not root:
        return None

    if owner_name.lower() == root['name'].lower():
        return root
    elif owner_name.lower() < root['name'].lower():
        return find_owner_bst(root['left'], owner_name)
    else:
        return find_owner_bst(root['right'], owner_name)


def min_node(node):
    # Find the smallest node in the BST
    current = node
    while current['left']:
        current = current['left']
    return current


def delete_owner_bst(root, owner_name):
    # Remove a trainer's entire pokedex from the BST
    if not root:
        return None
    # Search for the trainer in the right subtree
    if owner_name.lower() < root['name'].lower():
        root['left'] = delete_owner_bst(root['left'], owner_name)
    elif owner_name.lower() > root['name'].lower():
        root['right'] = delete_owner_bst(root['right'], owner_name)
    else:
        # Case 1: No left child
        if not root['left']:
            return root['right']
        # Case 2: No right child
        elif not root['right']:
            return root['left']
        # Case 3: If he has both children we replace with the smallest from right
        target = min_node(root['right'])
        root['name'] = target['name']
        root['pokedex'] = target['pokedex']
        root['right'] = delete_owner_bst(root['right'], target['name'])

    return root


########################
# 3) BST Traversals
########################

def bfs_traversal(root):
    # Print trainers level by level (breadth first)
    if not root:
        return
    # Start with root in queue
    queue = [root]
    while queue:
        # Get next trainer
        node = queue.pop(0)
        print(f"Owner: {node['name']}")
        display_pokemon_list(node['pokedex'])
        # Add children to queue if they exist
        if node['left']:
            queue.append(node['left'])
        if node['right']:
            queue.append(node['right'])


def pre_order(root):
    # Print in pre-order
    if not root:
        return
    print(f"Owner: {root['name']}")
    display_pokemon_list(root['pokedex'])
    pre_order(root['left'])
    pre_order(root['right'])


def in_order(root):
    # Print in in-order
    if not root:
        return
    in_order(root['left'])
    print(f"Owner: {root['name']}")
    display_pokemon_list(root['pokedex'])
    in_order(root['right'])


def post_order(root):
    # Print in post-order
    if not root:
        return
    post_order(root['left'])
    post_order(root['right'])
    print(f"Owner: {root['name']}")
    display_pokemon_list(root['pokedex'])


########################
# 4) Pokedex Operations
########################

def add_pokemon_to_owner(owner_node):
    # Add a new pokémon to trainer's collection
    poke_id = read_int_safe("Enter Pokemon ID to add: ")
    pokemon = get_poke_dict_by_id(poke_id)
    # Check if the pokémon exists
    if not pokemon:
        print(f"ID {poke_id} not found in Honen data.")
        return
    # Don't add if the trainer already has this pokémon
    pokemon_exists = False
    for p in owner_node['pokedex']:
        if p['ID'] == pokemon['ID']:
            pokemon_exists = True
            break

    if pokemon_exists:
        print("Pokemon already in the list. No changes made.")
        return
    # Add the new pokémon
    owner_node['pokedex'].append(pokemon)
    print(f"Pokemon {pokemon['Name']} (ID {pokemon['ID']}) added to {owner_node['name']}'s Pokedex.")


def release_pokemon_by_name(owner_node):
    name = input("Enter Pokemon Name to release: ")
    pokemon_index = None
    # Find the pokémon
    for i in range(len(owner_node['pokedex'])):
        if owner_node['pokedex'][i]['Name'].lower() == name.lower():
            pokemon_index = i
            break
    # If we found it we remove him
    if pokemon_index is not None:
        pokemon = owner_node['pokedex'].pop(pokemon_index)
        print(f"Releasing {pokemon['Name']} from {owner_node['name']}.")
    else:
        print(f"No Pokemon named '{name}' in {owner_node['name']}'s Pokedex.")


def evolve_pokemon_by_name(owner_node):
    name = input("Enter Pokemon Name to evolve: ")
    # Find the pokémon to evolve
    pokemon_index = None
    for i in range(len(owner_node['pokedex'])):
        if owner_node['pokedex'][i]['Name'].lower() == name.lower():
            pokemon_index = i
            break

    if pokemon_index is None:
        print(f"No Pokemon named '{name}' in {owner_node['name']}'s Pokedex.")
        return

    pokemon = owner_node['pokedex'][pokemon_index]
    # Check if he can evolve
    if pokemon['Can Evolve'] != 'TRUE':
        print(f"{pokemon['Name']} cannot evolve.")
        return
    # Get the evolution data
    evolution = get_poke_dict_by_id(pokemon['ID'] + 1)
    if not evolution:
        print(f"No evolution found for {pokemon['Name']}.")
        return

    print(f"Pokemon evolved from {pokemon['Name']} (ID {pokemon['ID']}) to {evolution['Name']} (ID {evolution['ID']}).")
    # Check if the trainer already has the evolved form
    evolution_exists = False
    for p in owner_node['pokedex']:
        if p['ID'] == evolution['ID']:
            evolution_exists = True
            break
    # Remove the old pokémon and add the evolved form
    owner_node['pokedex'].pop(pokemon_index)
    if evolution_exists:
        print(f"{evolution['Name']} was already present; releasing it immediately.")
    else:
        owner_node['pokedex'].append(evolution)


########################
# 5) Sorting Owners by # of Pokemon
########################

def gather_all_owners(root, arr):
    # Build an array of all trainers
    if not root:
        return
    gather_all_owners(root['left'], arr)
    arr.append(root)
    gather_all_owners(root['right'], arr)


def sort_owners_by_num_pokemon():
    # Sort trainers by pokémon count, then by name
    if not ownerRoot:
        print("No owners at all.")
        return
    owners = []
    gather_all_owners(ownerRoot, owners)
    # Bubble sort by pokémon count (high to low) and if the counts are equal we sort by name
    for i in range(len(owners)):
        for j in range(len(owners) - 1):
            owner1, owner2 = owners[j], owners[j + 1]
            len1, len2 = len(owner1['pokedex']), len(owner2['pokedex'])
            if len1 > len2 or (len1 == len2 and owner1['name'].lower() > owner2['name'].lower()):
                owners[j], owners[j + 1] = owners[j + 1], owners[j]
    # Printing the list
    print("=== The Owners we have, sorted by number of Pokemons ===")
    for owner in owners:
        count = len(owner['pokedex'])
        print(f"Owner: {owner['name']} (has {count} Pokemon)")


########################
# 6) Print All
########################

def print_all_owners():
    if not ownerRoot:
        print("No owners in the BST.")
        return

    print("1) BFS")
    print("2) Pre-Order")
    print("3) In-Order")
    print("4) Post-Order")
    choice = read_int_safe("Your choice: \n")

    if choice == 1:
        bfs_traversal(ownerRoot)
    elif choice == 2:
        pre_order(ownerRoot)
    elif choice == 3:
        in_order(ownerRoot)
    elif choice == 4:
        post_order(ownerRoot)


########################
# 7) The Display Filter Sub-Menu
########################

def display_filter_sub_menu(owner_node):
    while True:
        print("\n-- Display Filter Menu --")
        print("1. Only a certain Type")
        print("2. Only Evolvable")
        print("3. Only Attack above __")
        print("4. Only HP above __")
        print("5. Only names starting with letter(s)")
        print("6. All of them!")
        print("7. Back")
        choice = read_int_safe("Your choice: ")

        if choice == 1:
            # Show only specific type
            poke_type = input("Which Type? (e.g. GRASS, WATER): ")
            filtered = [p for p in owner_node['pokedex'] if p['Type'].lower() == poke_type.lower()]
            display_pokemon_list(filtered)

        elif choice == 2:
            # Show only pokémon that can evolve
            filtered = [p for p in owner_node['pokedex'] if p['Can Evolve'] == 'TRUE']
            display_pokemon_list(filtered)

        elif choice == 3:
            # Show only higher attack
            threshold = read_int_safe("Enter Attack threshold: ")
            filtered = [p for p in owner_node['pokedex'] if p['Attack'] > threshold]
            display_pokemon_list(filtered)

        elif choice == 4:
            # Show only higher hp
            threshold = read_int_safe("Enter HP threshold: ")
            filtered = [p for p in owner_node['pokedex'] if p['HP'] > threshold]
            display_pokemon_list(filtered)

        elif choice == 5:
            # Show only those who starts with specific letter
            start_letters = input("Starting letter(s): ")
            filtered = [p for p in owner_node['pokedex'] if p['Name'].lower().startswith(start_letters.lower())]
            display_pokemon_list(filtered)

        elif choice == 6:
            # Show all of them
            display_pokemon_list(owner_node['pokedex'])

        elif choice == 7:
            print("Back to Pokedex Menu.")
            break


########################
# 8) Sub-menu & Main menu
########################

def existing_pokedex():
    owner_name = input("Owner name: ")
    owner_node = find_owner_bst(ownerRoot, owner_name)

    if not owner_node:
        print(f"Owner '{owner_name}' not found.")
        return

    while True:
        print(f"\n-- {owner_node['name']}'s Pokedex Menu --")
        print("1. Add Pokemon")
        print("2. Display Pokedex")
        print("3. Release Pokemon")
        print("4. Evolve Pokemon")
        print("5. Back to Main")

        choice = read_int_safe("Your choice: ")
        if choice == 1:
            add_pokemon_to_owner(owner_node)
        elif choice == 2:
            display_filter_sub_menu(owner_node)
        elif choice == 3:
            release_pokemon_by_name(owner_node)
        elif choice == 4:
            evolve_pokemon_by_name(owner_node)
        elif choice == 5:
            print("Back to Main Menu.\n")
            break
        else:
            print("Invalid choice.")


def main_menu():
    while True:
        print("=== Main Menu ===")
        print("1. New Pokedex")
        print("2. Existing Pokedex")
        print("3. Delete a Pokedex")
        print("4. Display owners by number of Pokemon")
        print("5. Print All")
        print("6. Exit")
        return read_int_safe("Your choice: ")


def main():
    global ownerRoot
    while True:
        choice = main_menu()
        if choice == 1:
            # Create new trainer with starter pokémon
            owner_name = input("Owner name: ").strip()
            if find_owner_bst(ownerRoot, owner_name.lower()):
                print(f"Owner '{owner_name}' already exists. No new Pokedex created.")
                continue
            new_node = create_owner_node(owner_name)
            ownerRoot = insert_owner_bst(ownerRoot, new_node)
        elif choice == 2:
            # Enter existing trainer's Pokédex
            existing_pokedex()
        elif choice == 3:
            # Delete a trainer and their pokémons
            owner_name = input("Enter owner to delete: ")
            if not find_owner_bst(ownerRoot, owner_name):
                print(f"Owner '{owner_name}' not found.")
                continue
            print(f"Deleting {owner_name}'s entire Pokedex...")
            ownerRoot = delete_owner_bst(ownerRoot, owner_name)
            print("Pokedex deleted.")
        elif choice == 4:
            # Show trainers sorted by their pokémons
            sort_owners_by_num_pokemon()
        elif choice == 5:
            # Print all trainers in different orders
            print_all_owners()
        elif choice == 6:
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()