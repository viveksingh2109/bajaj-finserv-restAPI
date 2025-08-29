#!/usr/bin/env python3
"""
Script to validate the /bfhl API endpoint with official examples
Run this after starting the API server locally
"""

import requests
import json
import sys


def test_endpoint(base_url: str = "http://localhost:8000"):
    """Test the API endpoint with the provided examples"""
    
    print(f"Testing BFHL API at {base_url}")
    print("=" * 50)
    
    # Test cases from the specification
    test_cases = [
        {
            "name": "Example A",
            "data": ["a","1","334","4","R","$"],
            "expected": {
                "odd_numbers": ["1"],
                "even_numbers": ["334","4"],
                "alphabets": ["A","R"],
                "special_characters": ["$"],
                "sum": "339",
                "concat_string": "Ra"
            }
        },
        {
            "name": "Example B - Numbers only",
            "data": ["2","4","5","92"],
            "expected": {
                "odd_numbers": ["5"],
                "even_numbers": ["2","4","92"],
                "alphabets": [],
                "special_characters": [],
                "sum": "103",
                "concat_string": ""
            }
        },
        {
            "name": "Example C - Alphabets only",
            "data": ["A","C","Z","c","i"],
            "expected": {
                "odd_numbers": [],
                "even_numbers": [],
                "alphabets": ["A","C","Z","C","I"],
                "special_characters": [],
                "sum": "0",
                "concat_string": "IcZcA"
            }
        }
    ]
    
    all_passed = True
    
    for test_case in test_cases:
        print(f"Testing {test_case['name']}")
        print(f"Input: {test_case['data']}")
        
        try:
            payload = {"data": test_case["data"]}
            response = requests.post(f"{base_url}/bfhl", json=payload)
            
            if response.status_code != 200:
                print(f"❌ FAILED - Status code: {response.status_code}")
                all_passed = False
                continue
            
            result = response.json()
            
            # Verify expected values
            failed_checks = []
            for key, expected_value in test_case["expected"].items():
                actual_value = result.get(key)
                if actual_value != expected_value:
                    failed_checks.append(f"{key}: expected {expected_value}, got {actual_value}")
            
            if failed_checks:
                print(f"❌ FAILED - Value mismatches:")
                for check in failed_checks:
                    print(f"   {check}")
                all_passed = False
            else:
                print(f"✅ PASSED")
                
        except Exception as e:
            print(f"❌ ERROR: {e}")
            all_passed = False
        
        print()
    
    if all_passed:
        print("🎉 All tests passed!")
        return True
    else:
        print("💥 Some tests failed!")
        return False


if __name__ == "__main__":
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"
    success = test_endpoint(base_url)
    sys.exit(0 if success else 1)
