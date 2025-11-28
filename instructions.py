"""
instructions.py - Text constants for the Ruffier Test App

This module contains all the text instructions and messages displayed
throughout the application. Keeping texts in a separate file makes it
easy to modify messages and translate the app to other languages.
"""

# ============================================================================
# INTRO SCREEN TEXT
# ============================================================================
# This text is shown on the first screen to explain what the Ruffier test is
txt_instruction = '''
This app allows you to carry out an initial 
diagnostic of your health using a Ruffier test.

A Ruffier test is a stress test intended to 
evaluate the efficiency of the heart during 
physical strain.

The user calculates their pulse frequency 
over 15 seconds.

Then the user does 30 squats over 45 seconds.

After the strain, the pulse is calculated again:
- First 15 seconds after squats
- 30 seconds of rest
- Last 15 seconds of the minute
'''

# ============================================================================
# PULSE MEASUREMENT SCREEN TEXTS
# ============================================================================
# Text for the first pulse measurement (before exercise)
txt_test1 = '''Measure your pulse for 15 seconds.

Count your heartbeats and write 
the result in the field below.'''

# Text for the squat exercise screen
txt_test2 = '''Do 30 squats in 45 seconds.

Press the button "Start" to launch the counter.
Squat at the speed of the animated figure.'''

# Text for the second and third pulse measurements (after exercise)
txt_test3 = '''Measure your pulse twice within the next minute:

- During the first 15 seconds
- During the last 15 seconds of the minute

Write your results in the corresponding fields.'''

# ============================================================================
# SQUAT SCREEN TEXT
# ============================================================================
# Short instruction shown during the squat exercise
txt_sits = 'Do 30 squats in 45 seconds.'

# ============================================================================
# BUTTON LABELS
# ============================================================================
txt_start = 'Start Test'
txt_next = 'Next'
txt_restart = 'Restart'
txt_begin_squats = 'Start Squats'

# ============================================================================
# INPUT LABELS
# ============================================================================
txt_age_label = 'Enter your age:'
txt_pulse1_label = 'Pulse before exercise (P1):'
txt_pulse2_label = 'Pulse right after exercise (P2):'
txt_pulse3_label = 'Pulse after rest (P3):'

# ============================================================================
# ERROR MESSAGES
# ============================================================================
txt_error_age = 'Please enter a valid age (7-99)'
txt_error_pulse = 'Please enter a valid pulse value (1-200)'
txt_error_title = 'Input Error'

# ============================================================================
# SCREEN TITLES
# ============================================================================
txt_title_intro = 'Ruffier Test'
txt_title_pulse1 = 'Step 1: Initial Pulse'
txt_title_squats = 'Step 2: Squats'
txt_title_pulse2 = 'Step 3: Final Pulse Measurements'
txt_title_result = 'Your Results'

