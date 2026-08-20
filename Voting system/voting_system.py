def voting_system():
    print("Welcome to Voting System")
    print("------------------------")

    votes = {"A": 0, "B": 0, "C": 0}

    num_voters = int(input("Enter number of voters: "))

    for i in range(num_voters):
        print("\nVote for your candidate:")
        print("A, B, C")
        choice = input("Enter your vote: ").upper()

        if choice in votes:
            votes[choice] += 1
        else:
            print("Invalid vote")

    print("\n----- Results -----")
    for candidate, count in votes.items():
        print(candidate, ":", count)

    winner = max(votes, key=votes.get)
    print("Winner is:", winner)