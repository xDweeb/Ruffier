"""
ruffier.py - Ruffier Index Calculation Module

This module contains functions for calculating and interpreting the Ruffier index.
The Ruffier test evaluates heart efficiency during physical strain.

RUFFIER INDEX FORMULA:
    The sum of three pulse readings (before strain, right after strain, and after rest)
    ideally should be no more than 200 beats per minute.
    
    The pulse is measured for 15 seconds, then multiplied by 4 to get beats per minute:
        S = 4 * (P1 + P2 + P3)
    
    The Ruffier Index is calculated as:
        IR = (S - 200) / 10

EVALUATION TABLE BY AGE:
    Index Level     7-8         9-10        11-12       13-14       15+
    =========================================================================
    Perfect         < 6.5       < 5         < 3.5       < 2         < 0.5
    Good            6.5-12      5-10.5      3.5-9       2-7.5       0.5-6
    Satisfactory    12-17       10.5-15.5   9-14        7.5-12.5    6-11
    Weak            17-21       15.5-19.5   14-18       12.5-16.5   11-15
    Unsatisfactory  >= 21       >= 19.5     >= 18       >= 16.5     >= 15
"""

# ============================================================================
# TEXT CONSTANTS FOR RESULTS
# ============================================================================
# These texts are used to display the results to the user
txt_index = "Your Ruffier index: "
txt_workheart = "Heart efficiency: "

# Message for ages outside the valid range
txt_nodata = '''
Sorry, there is no data for that age.
This test is designed for ages 7-16.'''.strip()

# Result messages from worst (0) to best (4)
# Index 0 = Unsatisfactory, Index 4 = Perfect
txt_res = []
txt_res.append('''LOW
Go see your doctor ASAP!''')

txt_res.append('''SATISFACTORY
Go see your doctor for a checkup.''')

txt_res.append('''AVERAGE
Consider additional tests at the doctor.''')

txt_res.append('''GOOD
Your heart is working well!''')

txt_res.append('''EXCELLENT
Your heart efficiency is high!''')


# ============================================================================
# RUFFIER INDEX CALCULATION FUNCTION
# ============================================================================
def ruffier_index(P1, P2, P3):
    """
    Calculate the Ruffier index from three pulse measurements.
    
    Parameters:
        P1 (int): Pulse count for 15 seconds BEFORE exercise
        P2 (int): Pulse count for 15 seconds RIGHT AFTER exercise
        P3 (int): Pulse count for 15 seconds AFTER a short rest
    
    Returns:
        float: The Ruffier index value
    
    Formula:
        S = 4 * (P1 + P2 + P3)  -- total beats per minute
        IR = (S - 200) / 10     -- Ruffier index
    """
    # Calculate total pulse per minute (multiply by 4 since we measured for 15 seconds)
    S = 4 * (P1 + P2 + P3)
    
    # Calculate and return the Ruffier index
    # The further from 200, the worse the result
    IR = (S - 200) / 10
    
    return IR


# ============================================================================
# UNSATISFACTORY LEVEL BY AGE FUNCTION
# ============================================================================
def neud_level(age):
    """
    Determine the 'unsatisfactory' threshold for a given age.
    
    The unsatisfactory level decreases with age:
    - Age 7-8:   21
    - Age 9-10:  19.5
    - Age 11-12: 18
    - Age 13-14: 16.5
    - Age 15+:   15
    
    Parameters:
        age (int): The age of the person being tested
    
    Returns:
        float: The threshold value for 'unsatisfactory' result
        None: If age is outside the valid range (less than 7)
    """
    # Check if age is below minimum valid age
    if age < 7:
        return None
    
    # For ages 7-8, the unsatisfactory level is 21
    # Every 2 years, it decreases by 1.5 until reaching 15 at age 15+
    
    if age <= 8:
        return 21.0
    elif age <= 10:
        return 19.5
    elif age <= 12:
        return 18.0
    elif age <= 14:
        return 16.5
    else:
        # Age 15 and above
        return 15.0


# ============================================================================
# RUFFIER RESULT INTERPRETATION FUNCTION
# ============================================================================
def ruffier_result(r_index, level):
    """
    Interpret the Ruffier index and return a fitness level.
    
    The result levels are:
        0 - Unsatisfactory (very poor heart efficiency)
        1 - Weak
        2 - Satisfactory (average)
        3 - Good
        4 - Perfect (excellent heart efficiency)
    
    The thresholds between levels:
        - Unsatisfactory to Weak: difference of 4
        - Weak to Satisfactory: difference of 5
        - Satisfactory to Good: difference of 5.5
        - Good to Perfect: varies by age
    
    Parameters:
        r_index (float): The calculated Ruffier index
        level (float): The 'unsatisfactory' threshold for the person's age
    
    Returns:
        int: A number from 0 to 4 representing the fitness level
    """
    # If level is None (invalid age), return -1 to indicate error
    if level is None:
        return -1
    
    # Calculate the thresholds based on the unsatisfactory level
    # Level 0: Unsatisfactory - index >= level
    # Level 1: Weak - index >= (level - 4)
    # Level 2: Satisfactory - index >= (level - 9)  [4 + 5 = 9]
    # Level 3: Good - index >= (level - 14.5)  [9 + 5.5 = 14.5]
    # Level 4: Perfect - index < (level - 14.5)
    
    if r_index >= level:
        # Unsatisfactory result
        return 0
    elif r_index >= (level - 4):
        # Weak result
        return 1
    elif r_index >= (level - 9):
        # Satisfactory result
        return 2
    elif r_index >= (level - 14.5):
        # Good result
        return 3
    else:
        # Perfect result
        return 4


# ============================================================================
# MAIN TEST FUNCTION (PUBLIC API)
# ============================================================================
def test(P1, P2, P3, age):
    """
    Main function to perform the complete Ruffier test calculation.
    
    This function combines all the calculations and returns formatted
    text strings ready to be displayed in the app.
    
    Parameters:
        P1 (int): Pulse count for 15 seconds BEFORE exercise
        P2 (int): Pulse count for 15 seconds RIGHT AFTER exercise  
        P3 (int): Pulse count for 15 seconds AFTER rest
        age (int): Age of the person being tested
    
    Returns:
        tuple: (index_text, result_text)
            - index_text: String showing the Ruffier index value
            - result_text: String showing the interpretation/evaluation
    """
    # Calculate the Ruffier index
    r_index = ruffier_index(P1, P2, P3)
    
    # Get the unsatisfactory level for this age
    level = neud_level(age)
    
    # Format the index text
    index_text = txt_index + str(round(r_index, 1))
    
    # Check if we have valid data for this age
    if level is None:
        # Age is outside valid range
        result_text = txt_workheart + txt_nodata
    else:
        # Get the result level (0-4)
        result_level = ruffier_result(r_index, level)
        
        # Format the result text
        result_text = txt_workheart + txt_res[result_level]
    
    return index_text, result_text


# ============================================================================
# TEST CODE (runs only when file is executed directly)
# ============================================================================
if __name__ == "__main__":
    # Test the module with sample values
    print("Testing Ruffier module...")
    print("-" * 40)
    
    # Sample test: P1=15, P2=20, P3=17, Age=12
    test_P1, test_P2, test_P3, test_age = 15, 20, 17, 12
    index_text, result_text = test(test_P1, test_P2, test_P3, test_age)
    
    print(f"Test values: P1={test_P1}, P2={test_P2}, P3={test_P3}, Age={test_age}")
    print(index_text)
    print(result_text)
    print("-" * 40)
    print("Module test complete!")

