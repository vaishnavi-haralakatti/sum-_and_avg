def process_scores():
    scores = list(map(float, input("Enter scores separated by space: ").split()))
    
    total = sum(scores)
    avg = total / len(scores)
    maximum = max(scores)
    minimum = min(scores)

    print("\n--- ABC Branch Output ---")
    print("Sum of scores:", total)
    print("Average of scores:", avg)
    print("Maximum score:", maximum)
    print("Minimum score:", minimum)

if __name__ == "__main__":
    process_scores()