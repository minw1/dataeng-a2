#!/usr/bin/env python3
"""
Mapper for Swedish Pronoun Analysis
Processes Twitter/X JSON data to identify pronoun usage in unique tweets.

Input: JSON tweet objects (one per line via stdin)
Output: pronoun<TAB>1 for each pronoun found in unique tweets
"""

import sys
import json
import re

# Define pronouns to search for (case-insensitive)
PRONOUNS = ['han', 'hon', 'den', 'det', 'denna', 'denne', 'hen']

def process_tweet(tweet_json):
    """
    Process a single tweet and emit pronouns found.
    
    Args:
        tweet_json: JSON string representing one tweet
    
    Returns:
        None (prints to stdout)
    """
    try:
        # Parse JSON (except will handle if this fails)
        tweet = json.loads(tweet_json)
        
        if tweet["retweeted"]: #Keyerror will catch if 'retweeted' field is missing, which means it's not a valid tweet object
            return  # Skip retweets
        
        text = tweet["text"].lower()  # Convert to lowercase for case-insensitive matching
        #keyerror will catch if 'text' field is missing, which means it's not a valid tweet object
        
        for pronoun in PRONOUNS: #loop through list of pronouns, check if they exist as a word with regex, emit once per pronoun if so.
            num = len(re.findall(rf"\b{pronoun}\b", text)) #\b means word boundary (see re docs for details), so it will only match the pronoun as a whole word, not as part of another word
            #findall gives a list of all matches, so we can just take the length of that list.
            print(f"{pronoun}\t{num}") #emit pronoun and the count. (It might be 0, but that is okay.)
        
    except json.JSONDecodeError:
        # Skip malformed JSON
        pass
    except KeyError:
        # Skip tweets missing required fields
        pass

def main():
    # Read from stdin line by line
    for line in sys.stdin:
        line = line.strip()
        if line:
            process_tweet(line)

if __name__ == "__main__":
    main()
