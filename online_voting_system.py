# Registered users
users = {
    "sai": "1111",
    "ram": "2222",
    "anu": "3333",
    "raj": "4444"
}

# Candidates
candidates = ["A", "B", "C"]
votes = [0, 0, 0]

# Store voted users
voted_users = []

print("===== ONLINE VOTING SYSTEM =====")

while True:

    print("\n1. Login and Vote")
    print("2. Show Results")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        username = input("Username: ")
        password = input("Password: ")

        if username in users and users[username] == password:

            if username in voted_users:
                print("You already voted!")
                continue

            print("Login successful!")

            print("Candidates:")
            print("A")
            print("B")
            print("C")

            vote = input("Enter your vote (A/B/C): ").upper()

            if vote == "A":
                votes[0] += 1
            elif vote == "B":
                votes[1] += 1
            elif vote == "C":
                votes[2] += 1
            else:
                print("Invalid vote")
                continue

            voted_users.append(username)

            print("Vote recorded successfully!")

        else:
            print("Invalid login")

    elif choice == "2":

        print("\nVoting Results:")
        for i in range(len(candidates)):
            print(candidates[i], ":", votes[i], "votes")

        max_votes = max(votes)
        winner = candidates[votes.index(max_votes)]

        print("Current Winner:", winner)

    elif choice == "3":
        print("Voting closed")
        break

    else:
        print("Invalid choice")