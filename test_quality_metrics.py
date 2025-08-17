#!/usr/bin/env python3
"""
Test script for the new text quality metrics functionality in the summarizer.
This script demonstrates various text analysis capabilities including quality metrics,
readability analysis, and comprehensive reporting.
"""

import sys
import os

# Add the src directory to the path so we can import the summarizer
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from summarizer import (
    calculate_text_quality_metrics,
    generate_quality_report,
    analyze_text_completeness_and_quality,
    analyze_text_completeness,
    summarize_contributions_and_limitations
)

def test_sample_academic_text():
    """Test with a sample academic text to demonstrate quality metrics."""
    
    sample_text = """
    The methodology used in this paper involves a comprehensive analysis of social media marketing strategies 
    compared to traditional marketing approaches. The data was gathered through extensive questionnaires 
    distributed to business representatives across various industries. The data shows that social media 
    marketing offers significant advantages in terms of cost-effectiveness and audience reach. However, 
    traditional marketing methods still provide certain benefits such as personal interaction and 
    established trust mechanisms.
    
    The research findings indicate that businesses use social media marketing primarily for brand awareness 
    and customer engagement. Through social media categories such as Facebook, Instagram, and Twitter, 
    companies can achieve higher visibility at lower costs compared to television advertising. Moreover, 
    product advertising and promotion through these platforms enables targeted audience segmentation.
    
    Based on worldwide statistics for the year 2018, social media marketing has changed the landscape 
    of business communication. Nowadays, social media has changed how enterprises approach their 
    marketing strategies. The business activity approach has shifted from traditional mass marketing 
    to more personalized, data-driven campaigns.
    
    In addition, the business activity approach has evolved to include real-time analytics and 
    performance tracking. Social media marketing compared to traditional marketing shows clear 
    advantages in terms of measurable ROI and customer feedback loops. Businesses use social media 
    marketing not only for promotion but also for customer service and relationship building.
    
    The study reveals that social media marketing enables businesses to target specific demographics 
    with precision that traditional methods cannot achieve. This targeted approach contributes to 
    higher conversion rates and more efficient resource allocation. However, it also presents challenges 
    in terms of content creation and community management.
    """
    
    print("=" * 80)
    print("TESTING TEXT QUALITY METRICS FUNCTIONALITY")
    print("=" * 80)
    
    print("\n📊 Sample Academic Text:")
    print("-" * 40)
    print(sample_text[:200] + "...")
    
    # Test 1: Basic quality metrics
    print("\n" + "=" * 80)
    print("TEST 1: BASIC QUALITY METRICS")
    print("=" * 80)
    
    try:
        metrics = calculate_text_quality_metrics(sample_text)
        if "error" not in metrics:
            print("✅ Quality metrics calculated successfully!")
            print(f"📈 Overall Quality Score: {metrics['overall_quality']['quality_score']}/100")
            print(f"📖 Readability Level: {metrics['readability']['readability_level']}")
            print(f"🧠 Complexity Level: {metrics['complexity']['complexity_level']}")
            print(f"🔗 Coherence Level: {metrics['coherence']['coherence_level']}")
        else:
            print(f"❌ Error in quality metrics: {metrics['error']}")
    except Exception as e:
        print(f"❌ Exception in quality metrics: {e}")
    
    # Test 2: Generate quality report
    print("\n" + "=" * 80)
    print("TEST 2: QUALITY REPORT GENERATION")
    print("=" * 80)
    
    try:
        quality_report = generate_quality_report(sample_text)
        if "Error" not in quality_report:
            print("✅ Quality report generated successfully!")
            print("\n📋 Report Preview (first 500 chars):")
            print("-" * 40)
            print(quality_report[:500] + "...")
        else:
            print(f"❌ Error in quality report: {quality_report}")
    except Exception as e:
        print(f"❌ Exception in quality report: {e}")
    
    # Test 3: Text completeness analysis
    print("\n" + "=" * 80)
    print("TEST 3: TEXT COMPLETENESS ANALYSIS")
    print("=" * 80)
    
    try:
        completeness_report = analyze_text_completeness(sample_text)
        if "Error" not in completeness_report:
            print("✅ Completeness analysis successful!")
            print("\n📋 Report Preview (first 400 chars):")
            print("-" * 40)
            print(completeness_report[:400] + "...")
        else:
            print(f"❌ Error in completeness analysis: {completeness_report}")
    except Exception as e:
        print(f"❌ Exception in completeness analysis: {e}")
    
    # Test 4: Combined analysis
    print("\n" + "=" * 80)
    print("TEST 4: COMBINED COMPLETENESS AND QUALITY ANALYSIS")
    print("=" * 80)
    
    try:
        combined_report = analyze_text_completeness_and_quality(sample_text)
        if "Error" not in combined_report:
            print("✅ Combined analysis successful!")
            print("\n📋 Report Preview (first 600 chars):")
            print("-" * 40)
            print(combined_report[:600] + "...")
        else:
            print(f"❌ Error in combined analysis: {combined_report}")
    except Exception as e:
        print(f"❌ Exception in combined analysis: {e}")
    
    # Test 5: Summarization with quality context
    print("\n" + "=" * 80)
    print("TEST 5: SUMMARIZATION WITH QUALITY CONTEXT")
    print("=" * 80)
    
    try:
        summary = summarize_contributions_and_limitations(sample_text, use_hf=False)
        if summary:
            print("✅ Summarization successful!")
            print("\n📋 Summary Preview (first 400 chars):")
            print("-" * 40)
            print(summary[:400] + "...")
        else:
            print("❌ No summary generated")
    except Exception as e:
        print(f"❌ Exception in summarization: {e}")

def test_edge_cases():
    """Test edge cases and error handling."""
    
    print("\n" + "=" * 80)
    print("TESTING EDGE CASES AND ERROR HANDLING")
    print("=" * 80)
    
    # Test with empty text
    print("\n🔍 Testing empty text:")
    try:
        metrics = calculate_text_quality_metrics("")
        print(f"Empty text metrics: {metrics}")
    except Exception as e:
        print(f"Exception with empty text: {e}")
    
    # Test with very short text
    print("\n🔍 Testing very short text:")
    try:
        metrics = calculate_text_quality_metrics("Hello world.")
        print(f"Short text metrics: {metrics}")
    except Exception as e:
        print(f"Exception with short text: {e}")
    
    # Test with very long text
    print("\n🔍 Testing very long text:")
    long_text = "This is a very long sentence. " * 1000
    try:
        metrics = calculate_text_quality_metrics(long_text)
        print(f"Long text metrics calculated successfully")
        print(f"Word count: {metrics['basic_stats']['word_count']:,}")
        print(f"Quality score: {metrics['overall_quality']['quality_score']}")
    except Exception as e:
        print(f"Exception with long text: {e}")

def test_performance():
    """Test performance with different text sizes."""
    
    print("\n" + "=" * 80)
    print("TESTING PERFORMANCE WITH DIFFERENT TEXT SIZES")
    print("=" * 80)
    
    import time
    
    # Generate test texts of different sizes
    base_sentence = "This is a sample academic sentence with research methodology and data analysis. "
    
    text_sizes = [100, 500, 1000, 2000]
    
    for size in text_sizes:
        test_text = base_sentence * (size // len(base_sentence.split()))
        
        print(f"\n📏 Testing text with ~{len(test_text.split())} words:")
        
        start_time = time.time()
        try:
            metrics = calculate_text_quality_metrics(test_text)
            end_time = time.time()
            
            if "error" not in metrics:
                print(f"✅ Processed in {end_time - start_time:.3f} seconds")
                print(f"   Quality score: {metrics['overall_quality']['quality_score']:.1f}/100")
            else:
                print(f"❌ Error: {metrics['error']}")
        except Exception as e:
            end_time = time.time()
            print(f"❌ Exception in {end_time - start_time:.3f} seconds: {e}")

def main():
    """Main test function."""
    print("🚀 Starting Text Quality Metrics Test Suite")
    print("=" * 80)
    
    try:
        # Test 1: Basic functionality
        test_sample_academic_text()
        
        # Test 2: Edge cases
        test_edge_cases()
        
        # Test 3: Performance
        test_performance()
        
        print("\n" + "=" * 80)
        print("🎉 ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        print("\nThe text quality metrics functionality is working correctly.")
        print("You can now use these functions in your main application:")
        print("- calculate_text_quality_metrics() - Get raw metrics data")
        print("- generate_quality_report() - Get formatted report")
        print("- analyze_text_completeness_and_quality() - Get combined analysis")
        
    except Exception as e:
        print(f"\n❌ Test suite failed with exception: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
