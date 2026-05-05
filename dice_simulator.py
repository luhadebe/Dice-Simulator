import argparse
import random

def my_dice_simulator(dice, faces, rolls, weights, bins):  
    if weights == None:
        weights = [1] * faces

    sum_of_weights = sum(weights)
    new_weights = [weight / sum_of_weights for weight in weights]
    
    all_outcomes = []

    for i in range(rolls):
        roll_outcomes = 0
        for j in range(dice):
            roll_outcomes += random.choices(range(1, faces + 1), weights=new_weights)[0]
        all_outcomes.append(roll_outcomes)
    
    
    mean = sum(all_outcomes) / len(all_outcomes)
    #mean = mean_sum / outcomes
    #print(mean)
    
    all_outcomes.sort()
    outcomes = len(all_outcomes)
    if outcomes % 2 == 0:
        median1 = all_outcomes[outcomes//2] 
        median2 = all_outcomes[outcomes//2 - 1] 
        median = (median1 + median2)/2
    else: 
        median = all_outcomes[outcomes//2]

    
    outcome_count = {}
    for outcome in all_outcomes:
        if outcome in outcome_count:
            outcome_count[outcome] += 1
        else:
            outcome_count[outcome] = 1
    mode = max(outcome_count, key=outcome_count.get)

    mean_diff = sum((x - mean) ** 2 for x in all_outcomes)
    variance = mean_diff / outcomes
    standard_dev = variance ** 0.5

    frequency = outcome_count

    print(f"Number of Dice: {dice}")
    print(f"Number of Rolls: {rolls}")
    print(f"Weights: {weights}")
    
    
    print(f"Frequency Distribution:")
    print("Outcome  Frequency")
    for outcome, count in sorted(outcome_count.items()):
        print(f"{outcome:<8} {count}")

    min_sum = dice * 1
    max_sum = dice * faces
    
    bin_size = (max_sum - min_sum + 1) // bins
    if bin_size == 0:
        bin_size = 1
    
    histogram = [0] * bins
    
    for roll_sum in all_outcomes:
        bin_index = (roll_sum - min_sum) // bin_size
        if bin_index >= bins:
            bin_index = bins - 1
        histogram[bin_index] += 1

    print("\nHistogram:")
    for i in range(bins):
        bin_range_start = min_sum + i * bin_size
        bin_range_end = min_sum + (i + 1) * bin_size - 1
        if i == bins - 1:
            bin_range_end = max_sum
        bin_range = f"{bin_range_start}-{bin_range_end}"
        print(f"{bin_range}:  {'*' * histogram[i]}")
    
    print("\nSummary Statistics:")
    print(f"Mean: {mean:.1f}")
    print(f"Median: {median}")
    print(f"Mode: {mode}")
    print(f"Variance: {variance:.1f}")
    print(f"Standard Deviation: {standard_dev:.1f}")

def parsing():
    parser = argparse.ArgumentParser(description="Dice simulator")
    
    parser.add_argument("--dice", type=int, default=2, help="")
    parser.add_argument("--faces", type=int, default=6, help="")
    parser.add_argument("--rolls", type=int, default=1000, help="")
    parser.add_argument("--weights", type=str, default="1,1,1,1,2,2", help="")
    parser.add_argument("--bins", type=int, default=5, help="")

    args = parser.parse_args()

    weights = list(map(int, args.weights.split(',')))
    
    my_dice_simulator(args.dice, args.faces, args.rolls, weights, args.bins)
if __name__ == "__main__":
    parsing()
