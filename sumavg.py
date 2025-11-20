def process_scores():
    scores = list(map(float, input("Enter scores separated by space: ").split()))
    
    total = sum(scores)
    avg = total / len(scores)

    print("\n--- Main Branch Output ---")
    print("Sum of scores:", total)
    print("Average of scores:", avg)

if __name__ == "__main__":
    process_scores()