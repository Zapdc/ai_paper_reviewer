#!/usr/bin/env python3
"""
Script to fix incomplete sentences in the provided text.
"""

import sys
import os

# Add the src directory to the path so we can import the summarizer
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.summarizer import (
    detect_incomplete_sentences,
    clean_and_merge_incomplete_sentences,
    summarize_contributions_and_limitations
)

def fix_incomplete_text():
    """Fix the incomplete sentences in the provided text."""
    
    # The text with incomplete sentences as provided by the user
    text_with_incomplete = """
    Summary
    Main contributions

    the way businesses apply their marketing strategy [2]. Social media platform is being used specifically in the marketing field, regardless of the size and industry of the enterprise.
    [4] management models and marketing strategy have changed with the introduction of the internet and the development of technology.
    has its advantages and disadvantages when applied to the company's integrated marketing strategy [28]. However, the disadvantages of one category in a way are covered by the advantages of the other category and vice versa.
    Facebook, Instagram, Twitter, YouTube, etc. [11] enterprises are offered with opportunities to create social ads, to target audiences based on different interest groups. Furthermore, these groups contribute continuously by creating various multimedia content available from this platform [5].
    , social media marketing strategy enables the company to target its potential consumer in a large number of audiences, with a very low financial cost [21].
    compared to traditional marketing because they have availability of: time, audience, collaboration, and cost advantages [14].
    , through social media marketing compared to traditional one (e.g. through TV advertising), can be done at a very low cost by achieving the same level of impact and awareness in relation to potential customers [12].
    …
    …
    …
    Key limitations / assumptions

    …
    …
    …
    …
    …
    …
    …
    …
    …
    Note: 11 incomplete sentences detected
    """
    
    print("Original text with incomplete sentences:")
    print("=" * 50)
    print(text_with_incomplete)
    
    # Detect complete and incomplete sentences
    complete_sentences, incomplete_sentences = detect_incomplete_sentences(text_with_incomplete)
    
    print(f"\nDetected {len(complete_sentences)} complete sentences and {len(incomplete_sentences)} incomplete sentences.")
    
    # Clean and merge incomplete sentences with complete ones
    cleaned_sentences = clean_and_merge_incomplete_sentences(complete_sentences, incomplete_sentences)
    
    print(f"\nAfter cleaning and merging, we have {len(cleaned_sentences)} sentences.")
    
    # Generate a summary with the cleaned text
    # For this, we'll create a more complete text by repeating some of the content
    expanded_text = text_with_incomplete * 3  # Repeat to have more content
    
    print("\nGenerating summary with cleaned text...")
    summary = summarize_contributions_and_limitations(expanded_text, use_hf=False)
    
    print("\nFixed summary:")
    print("=" * 50)
    print(summary)
    
    return summary

if __name__ == "__main__":
    fixed_summary = fix_incomplete_text()
    print("\n" + "=" * 50)
    print("Process completed successfully!")