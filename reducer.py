#!/usr/bin/env python3
"""
Reducer for Swedish Pronoun Analysis
Aggregates pronoun counts from mapper output.

Input: pronoun<TAB>1 pairs (sorted by key from Hadoop)
Output: pronoun<TAB>total_count for each pronoun
"""

import sys

def main():
    """
    Read sorted key-value pairs and sum counts for each pronoun.
    
    Hadoop guarantees that all values for the same key arrive consecutively,
    so we can aggregate by tracking when the key changes.
    """
    current_pronoun = None
    current_count = 0
    
    # Input comes sorted by key (pronoun) from Hadoop
    for line in sys.stdin:
        line = line.strip() # Remove any leading/trailing whitespace
        
        pronoun, count = line.split("\t")
        count = int(count)
        
        if current_pronoun == pronoun: # Same pronoun as before, accumulate count
            current_count += count
        else: #there is a new pronoun, so...
            if current_pronoun is not None: # Emit the count for the previous pronoun (if there is one)
                print(f"{current_pronoun}\t{current_count}")
            current_pronoun = pronoun # Start counting for the new pronoun
            current_count = count
    
    # Emit the last pronoun count because the loop will end without emitting it
    if current_pronoun is not None:
        print(f"{current_pronoun}\t{current_count}")

if __name__ == "__main__":
    main()
