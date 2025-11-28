"""
main_app.py - Ruffier Test Mobile Application

This is the main application file for the Ruffier Test app.
The Ruffier test is a fitness assessment that evaluates heart efficiency
during physical strain by measuring pulse before and after exercise.

THE RUFFIER TEST PROCEDURE:
1. Measure pulse for 15 seconds (P1 - before exercise)
2. Do 30 squats in 45 seconds
3. Measure pulse for 15 seconds (P2 - right after exercise)
4. Rest for 30 seconds
5. Measure pulse for 15 seconds (P3 - after rest)
6. Calculate Ruffier Index and display results

SCREENS IN THIS APP:
- IntroScreen: Welcome and instructions
- Pulse1Screen: First pulse measurement (before exercise)
- SquatScreen: Squat exercise with animation
- Pulse2Screen: Second and third pulse measurements (after exercise)
- ResultScreen: Display calculated results

Author: World of Code Project
"""

# ============================================================================
# IMPORTS
# ============================================================================
# Kivy core imports
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.clock import Clock

# Import our custom modules
from instructions import *
from ruffier import test as ruffier_test
from seconds import Seconds
from runner import Runner
from sits import Sits

# ============================================================================
# COLOR THEME
# ============================================================================
# Define colors for consistent styling throughout the app
COLORS = {
    'primary': get_color_from_hex('#3498db'),      # Blue - buttons, accents
    'secondary': get_color_from_hex('#2ecc71'),    # Green - success, positive
    'warning': get_color_from_hex('#e74c3c'),      # Red - warnings, errors
    'background': get_color_from_hex('#2c3e50'),   # Dark blue - backgrounds
    'text': get_color_from_hex('#ecf0f1'),         # Light - text
    'accent': get_color_from_hex('#9b59b6'),       # Purple - highlights
}

# Set window background color
Window.clearcolor = COLORS['background']


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def validate_age(age_text):
    """
    Validate age input.
    
    Parameters:
        age_text (str): The age input from the user
    
    Returns:
        tuple: (is_valid, age_value or error_message)
    """
    try:
        age = int(age_text.strip())
        if 7 <= age <= 99:
            return True, age
        else:
            return False, txt_error_age
    except ValueError:
        return False, txt_error_age


def validate_pulse(pulse_text):
    """
    Validate pulse input.
    
    Parameters:
        pulse_text (str): The pulse input from the user
    
    Returns:
        tuple: (is_valid, pulse_value or error_message)
    """
    try:
        pulse = int(pulse_text.strip())
        if 1 <= pulse <= 200:
            return True, pulse
        else:
            return False, txt_error_pulse
    except ValueError:
        return False, txt_error_pulse


def show_error_popup(message):
    """
    Display an error popup to the user.
    
    Parameters:
        message (str): The error message to display
    """
    # Create popup content
    content = BoxLayout(orientation='vertical', padding=20, spacing=10)
    
    # Error message label
    error_label = Label(
        text=message,
        font_size='18sp',
        halign='center',
        valign='middle'
    )
    error_label.bind(size=error_label.setter('text_size'))
    
    # Close button
    close_btn = Button(
        text='OK',
        size_hint_y=0.4,
        background_color=COLORS['primary']
    )
    
    content.add_widget(error_label)
    content.add_widget(close_btn)
    
    # Create and show the popup
    popup = Popup(
        title=txt_error_title,
        content=content,
        size_hint=(0.8, 0.4),
        auto_dismiss=False
    )
    
    # Bind close button to dismiss popup
    close_btn.bind(on_press=popup.dismiss)
    
    popup.open()


def create_styled_button(text, callback=None, color=None):
    """
    Create a consistently styled button.
    
    Parameters:
        text (str): Button text
        callback (function): Function to call on press
        color: Button background color (default: primary color)
    
    Returns:
        Button: Styled button widget
    """
    if color is None:
        color = COLORS['primary']
    
    btn = Button(
        text=text,
        font_size='20sp',
        size_hint_y=None,
        height=60,
        background_color=color,
        background_normal='',
        bold=True
    )
    
    if callback:
        btn.bind(on_press=callback)
    
    return btn


def create_styled_input(hint_text='', input_filter='int'):
    """
    Create a consistently styled text input.
    
    Parameters:
        hint_text (str): Placeholder text
        input_filter (str): Filter type ('int' for numbers only)
    
    Returns:
        TextInput: Styled text input widget
    """
    return TextInput(
        hint_text=hint_text,
        font_size='24sp',
        size_hint_y=None,
        height=50,
        multiline=False,
        input_filter=input_filter,
        halign='center',
        padding=[10, 10],
        background_color=(1, 1, 1, 0.9),
        foreground_color=(0, 0, 0, 1)
    )


# ============================================================================
# INTRO SCREEN
# ============================================================================
class IntroScreen(Screen):
    """
    The first screen of the app showing welcome message and instructions.
    
    This screen explains what the Ruffier test is and asks for the user's age.
    The user must enter a valid age (7-99) before proceeding.
    """
    
    def __init__(self, **kwargs):
        super(IntroScreen, self).__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Title label
        title = Label(
            text=txt_title_intro,
            font_size='32sp',
            size_hint_y=0.1,
            bold=True,
            color=COLORS['text']
        )
        
        # Instructions text
        instructions = Label(
            text=txt_instruction,
            font_size='16sp',
            size_hint_y=0.45,
            halign='center',
            valign='top',
            color=COLORS['text']
        )
        instructions.bind(size=instructions.setter('text_size'))
        
        # Age input section
        age_section = BoxLayout(orientation='vertical', size_hint_y=0.25, spacing=10)
        
        age_label = Label(
            text=txt_age_label,
            font_size='20sp',
            size_hint_y=0.4,
            color=COLORS['text']
        )
        
        self.age_input = create_styled_input(hint_text='Enter age (7-99)')
        
        age_section.add_widget(age_label)
        age_section.add_widget(self.age_input)
        
        # Start button
        start_btn = create_styled_button(
            text=txt_start,
            callback=self.go_to_pulse1,
            color=COLORS['secondary']
        )
        start_btn.size_hint_y = 0.1
        
        # Add all widgets to layout
        layout.add_widget(title)
        layout.add_widget(instructions)
        layout.add_widget(age_section)
        layout.add_widget(start_btn)
        
        self.add_widget(layout)
    
    def go_to_pulse1(self, instance):
        """
        Validate age and navigate to the first pulse measurement screen.
        """
        # Validate age input
        is_valid, result = validate_age(self.age_input.text)
        
        if is_valid:
            # Store age in app for later use
            app = App.get_running_app()
            app.user_age = result
            
            # Navigate to pulse1 screen
            self.manager.transition = SlideTransition(direction='left')
            self.manager.current = 'pulse1'
        else:
            # Show error popup
            show_error_popup(result)


# ============================================================================
# PULSE 1 SCREEN (Before Exercise)
# ============================================================================
class Pulse1Screen(Screen):
    """
    Screen for measuring the first pulse (before exercise).
    
    The user counts their heartbeats for 15 seconds using a countdown timer,
    then enters the count. This is the P1 value in the Ruffier formula.
    """
    
    def __init__(self, **kwargs):
        super(Pulse1Screen, self).__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Title
        title = Label(
            text=txt_title_pulse1,
            font_size='28sp',
            size_hint_y=0.1,
            bold=True,
            color=COLORS['text']
        )
        
        # Instructions
        instructions = Label(
            text=txt_test1,
            font_size='18sp',
            size_hint_y=0.2,
            halign='center',
            valign='middle',
            color=COLORS['text']
        )
        instructions.bind(size=instructions.setter('text_size'))
        
        # Timer section
        timer_section = BoxLayout(orientation='vertical', size_hint_y=0.25, spacing=5)
        
        timer_label = Label(
            text='Seconds remaining:',
            font_size='18sp',
            size_hint_y=0.3,
            color=COLORS['text']
        )
        
        # Countdown timer (15 seconds for pulse measurement)
        self.timer = Seconds(total=15)
        self.timer.color = COLORS['secondary']
        
        timer_section.add_widget(timer_label)
        timer_section.add_widget(self.timer)
        
        # Start timer button
        self.start_btn = create_styled_button(
            text='Start 15s Timer',
            callback=self.start_timer,
            color=COLORS['accent']
        )
        self.start_btn.size_hint_y = 0.08
        
        # Pulse input section
        input_section = BoxLayout(orientation='vertical', size_hint_y=0.2, spacing=10)
        
        pulse_label = Label(
            text=txt_pulse1_label,
            font_size='18sp',
            size_hint_y=0.4,
            color=COLORS['text']
        )
        
        self.pulse_input = create_styled_input(hint_text='Pulse count (e.g., 18)')
        
        input_section.add_widget(pulse_label)
        input_section.add_widget(self.pulse_input)
        
        # Next button
        next_btn = create_styled_button(
            text=txt_next,
            callback=self.go_to_squats,
            color=COLORS['secondary']
        )
        next_btn.size_hint_y = 0.1
        
        # Add all widgets
        layout.add_widget(title)
        layout.add_widget(instructions)
        layout.add_widget(timer_section)
        layout.add_widget(self.start_btn)
        layout.add_widget(input_section)
        layout.add_widget(next_btn)
        
        self.add_widget(layout)
    
    def on_enter(self):
        """Called when screen is displayed. Reset the timer."""
        self.timer.restart(total=15)
        self.pulse_input.text = ''
        self.start_btn.disabled = False
    
    def start_timer(self, instance):
        """Start the 15-second countdown timer."""
        self.timer.start()
        self.start_btn.disabled = True
    
    def go_to_squats(self, instance):
        """Validate pulse input and navigate to squat screen."""
        is_valid, result = validate_pulse(self.pulse_input.text)
        
        if is_valid:
            # Store P1 in app
            app = App.get_running_app()
            app.pulse1 = result
            
            # Stop timer if still running
            self.timer.stop()
            
            # Navigate to squat screen
            self.manager.transition = SlideTransition(direction='left')
            self.manager.current = 'squats'
        else:
            show_error_popup(result)


# ============================================================================
# SQUAT SCREEN
# ============================================================================
class SquatScreen(Screen):
    """
    Screen for the squat exercise phase.
    
    The user performs 30 squats in 45 seconds, guided by an animated figure.
    A counter shows progress (e.g., "15 / 30").
    """
    
    def __init__(self, **kwargs):
        super(SquatScreen, self).__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Title
        title = Label(
            text=txt_title_squats,
            font_size='28sp',
            size_hint_y=0.08,
            bold=True,
            color=COLORS['text']
        )
        
        # Instructions
        instructions = Label(
            text=txt_test2,
            font_size='16sp',
            size_hint_y=0.12,
            halign='center',
            valign='middle',
            color=COLORS['text']
        )
        instructions.bind(size=instructions.setter('text_size'))
        
        # Animation area (the runner doing squats)
        self.runner = Runner(total_squats=30, total_time=45)
        self.runner.size_hint_y = 0.4
        
        # Squat counter
        self.sits_counter = Sits(total=30)
        self.sits_counter.size_hint_y = 0.12
        self.sits_counter.color = COLORS['secondary']
        
        # Time remaining label
        self.time_label = Label(
            text='Time: 45s',
            font_size='24sp',
            size_hint_y=0.08,
            color=COLORS['accent']
        )
        
        # Start button
        self.start_btn = create_styled_button(
            text=txt_begin_squats,
            callback=self.start_exercise,
            color=COLORS['accent']
        )
        self.start_btn.size_hint_y = 0.1
        
        # Skip button (for testing or if user can't complete)
        self.next_btn = create_styled_button(
            text=txt_next,
            callback=self.go_to_pulse2,
            color=COLORS['secondary']
        )
        self.next_btn.size_hint_y = 0.1
        self.next_btn.disabled = True
        
        # Add all widgets
        layout.add_widget(title)
        layout.add_widget(instructions)
        layout.add_widget(self.runner)
        layout.add_widget(self.sits_counter)
        layout.add_widget(self.time_label)
        layout.add_widget(self.start_btn)
        layout.add_widget(self.next_btn)
        
        self.add_widget(layout)
        
        # Timer event reference
        self.time_event = None
        self.time_remaining = 45
    
    def on_enter(self):
        """Called when screen is displayed. Reset everything."""
        self.runner.stop()
        self.sits_counter.reset()
        self.time_remaining = 45
        self.time_label.text = 'Time: 45s'
        self.start_btn.disabled = False
        self.next_btn.disabled = True
    
    def start_exercise(self, instance):
        """Start the squat exercise with animation and counter."""
        self.start_btn.disabled = True
        self.time_remaining = 45
        
        # Start the animation, passing the counter's next method as callback
        self.runner.start(callback=self.sits_counter.next)
        
        # Start time countdown
        self.time_event = Clock.schedule_interval(self.update_time, 1)
    
    def update_time(self, dt):
        """Update the time remaining display."""
        self.time_remaining -= 1
        self.time_label.text = f'Time: {self.time_remaining}s'
        
        if self.time_remaining <= 0:
            # Time's up!
            self.exercise_complete()
            return False
        return True
    
    def exercise_complete(self):
        """Called when exercise is complete (time ran out or all squats done)."""
        # Stop the animation
        self.runner.stop()
        
        # Cancel time update if still running
        if self.time_event:
            self.time_event.cancel()
        
        # Enable next button
        self.next_btn.disabled = False
        self.time_label.text = 'Exercise Complete!'
    
    def go_to_pulse2(self, instance):
        """Navigate to second pulse measurement screen."""
        # Stop everything
        self.runner.stop()
        if self.time_event:
            self.time_event.cancel()
        
        # Navigate
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'pulse2'


# ============================================================================
# PULSE 2 SCREEN (After Exercise)
# ============================================================================
class Pulse2Screen(Screen):
    """
    Screen for measuring pulse after exercise.
    
    The user measures pulse twice:
    - P2: Right after exercise (first 15 seconds)
    - P3: After 30 seconds rest (last 15 seconds of the minute)
    
    The timer guides through both measurements with a rest period in between.
    """
    
    def __init__(self, **kwargs):
        super(Pulse2Screen, self).__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Title
        title = Label(
            text=txt_title_pulse2,
            font_size='26sp',
            size_hint_y=0.08,
            bold=True,
            color=COLORS['text']
        )
        
        # Instructions
        instructions = Label(
            text=txt_test3,
            font_size='16sp',
            size_hint_y=0.15,
            halign='center',
            valign='middle',
            color=COLORS['text']
        )
        instructions.bind(size=instructions.setter('text_size'))
        
        # Phase indicator
        self.phase_label = Label(
            text='Phase: Measure P2 (right after exercise)',
            font_size='18sp',
            size_hint_y=0.06,
            color=COLORS['accent'],
            bold=True
        )
        
        # Timer section
        timer_section = BoxLayout(orientation='vertical', size_hint_y=0.18, spacing=5)
        
        timer_label = Label(
            text='Seconds:',
            font_size='16sp',
            size_hint_y=0.3,
            color=COLORS['text']
        )
        
        self.timer = Seconds(total=15)
        self.timer.color = COLORS['secondary']
        
        timer_section.add_widget(timer_label)
        timer_section.add_widget(self.timer)
        
        # Start/Continue button
        self.action_btn = create_styled_button(
            text='Start P2 Timer (15s)',
            callback=self.handle_phase,
            color=COLORS['accent']
        )
        self.action_btn.size_hint_y = 0.08
        
        # Input section for P2
        p2_section = BoxLayout(orientation='vertical', size_hint_y=0.12, spacing=5)
        p2_label = Label(text=txt_pulse2_label, font_size='16sp', size_hint_y=0.4, color=COLORS['text'])
        self.pulse2_input = create_styled_input(hint_text='Pulse after exercise')
        p2_section.add_widget(p2_label)
        p2_section.add_widget(self.pulse2_input)
        
        # Input section for P3
        p3_section = BoxLayout(orientation='vertical', size_hint_y=0.12, spacing=5)
        p3_label = Label(text=txt_pulse3_label, font_size='16sp', size_hint_y=0.4, color=COLORS['text'])
        self.pulse3_input = create_styled_input(hint_text='Pulse after rest')
        p3_section.add_widget(p3_label)
        p3_section.add_widget(self.pulse3_input)
        
        # Calculate button
        calc_btn = create_styled_button(
            text='Calculate Results',
            callback=self.calculate_results,
            color=COLORS['secondary']
        )
        calc_btn.size_hint_y = 0.1
        
        # Add all widgets
        layout.add_widget(title)
        layout.add_widget(instructions)
        layout.add_widget(self.phase_label)
        layout.add_widget(timer_section)
        layout.add_widget(self.action_btn)
        layout.add_widget(p2_section)
        layout.add_widget(p3_section)
        layout.add_widget(calc_btn)
        
        self.add_widget(layout)
        
        # Track which phase we're in (1=P2, 2=rest, 3=P3)
        self.current_phase = 1
    
    def on_enter(self):
        """Called when screen is displayed. Reset everything."""
        self.current_phase = 1
        self.timer.restart(total=15)
        self.pulse2_input.text = ''
        self.pulse3_input.text = ''
        self.phase_label.text = 'Phase: Measure P2 (right after exercise)'
        self.action_btn.text = 'Start P2 Timer (15s)'
        self.action_btn.disabled = False
    
    def handle_phase(self, instance):
        """Handle the different phases of measurement."""
        if self.current_phase == 1:
            # Start P2 measurement timer
            self.timer.restart(total=15, callback=self.phase_complete)
            self.timer.start()
            self.action_btn.disabled = True
        elif self.current_phase == 2:
            # Start rest period timer
            self.timer.restart(total=30, callback=self.phase_complete)
            self.timer.start()
            self.action_btn.disabled = True
        elif self.current_phase == 3:
            # Start P3 measurement timer
            self.timer.restart(total=15, callback=self.phase_complete)
            self.timer.start()
            self.action_btn.disabled = True
    
    def phase_complete(self):
        """Called when a timer phase completes."""
        if self.current_phase == 1:
            # P2 measurement done, now rest
            self.current_phase = 2
            self.phase_label.text = 'Phase: Rest (30 seconds)'
            self.action_btn.text = 'Start Rest Timer (30s)'
            self.action_btn.disabled = False
        elif self.current_phase == 2:
            # Rest done, now P3
            self.current_phase = 3
            self.phase_label.text = 'Phase: Measure P3 (after rest)'
            self.action_btn.text = 'Start P3 Timer (15s)'
            self.action_btn.disabled = False
        elif self.current_phase == 3:
            # All done
            self.phase_label.text = 'All measurements complete!'
            self.action_btn.text = 'Done!'
            self.action_btn.disabled = True
    
    def calculate_results(self, instance):
        """Validate inputs and navigate to results screen."""
        # Validate P2
        is_valid_p2, result_p2 = validate_pulse(self.pulse2_input.text)
        if not is_valid_p2:
            show_error_popup(f'P2: {result_p2}')
            return
        
        # Validate P3
        is_valid_p3, result_p3 = validate_pulse(self.pulse3_input.text)
        if not is_valid_p3:
            show_error_popup(f'P3: {result_p3}')
            return
        
        # Store values in app
        app = App.get_running_app()
        app.pulse2 = result_p2
        app.pulse3 = result_p3
        
        # Stop timer if running
        self.timer.stop()
        
        # Navigate to results
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current = 'result'


# ============================================================================
# RESULT SCREEN
# ============================================================================
class ResultScreen(Screen):
    """
    Screen displaying the final Ruffier test results.
    
    Shows the calculated Ruffier index and an interpretation of what it means
    for the user's heart efficiency.
    """
    
    def __init__(self, **kwargs):
        super(ResultScreen, self).__init__(**kwargs)
        
        # Main layout
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Title
        title = Label(
            text=txt_title_result,
            font_size='32sp',
            size_hint_y=0.1,
            bold=True,
            color=COLORS['text']
        )
        
        # Results display area
        results_box = BoxLayout(orientation='vertical', size_hint_y=0.5, spacing=10)
        
        # Input values summary
        self.summary_label = Label(
            text='',
            font_size='16sp',
            size_hint_y=0.3,
            halign='center',
            valign='middle',
            color=COLORS['text']
        )
        self.summary_label.bind(size=self.summary_label.setter('text_size'))
        
        # Ruffier index display
        self.index_label = Label(
            text='',
            font_size='24sp',
            size_hint_y=0.3,
            halign='center',
            bold=True,
            color=COLORS['secondary']
        )
        
        # Result interpretation
        self.result_label = Label(
            text='',
            font_size='20sp',
            size_hint_y=0.4,
            halign='center',
            valign='middle',
            color=COLORS['text']
        )
        self.result_label.bind(size=self.result_label.setter('text_size'))
        
        results_box.add_widget(self.summary_label)
        results_box.add_widget(self.index_label)
        results_box.add_widget(self.result_label)
        
        # Restart button
        restart_btn = create_styled_button(
            text=txt_restart,
            callback=self.restart_test,
            color=COLORS['primary']
        )
        restart_btn.size_hint_y = 0.15
        
        # Add all widgets
        layout.add_widget(title)
        layout.add_widget(results_box)
        layout.add_widget(restart_btn)
        
        self.add_widget(layout)
    
    def on_enter(self):
        """Calculate and display results when screen is shown."""
        app = App.get_running_app()
        
        # Get stored values
        age = app.user_age
        p1 = app.pulse1
        p2 = app.pulse2
        p3 = app.pulse3
        
        # Display input summary
        self.summary_label.text = (
            f'Age: {age} years\n'
            f'P1 (before): {p1} beats/15s\n'
            f'P2 (after exercise): {p2} beats/15s\n'
            f'P3 (after rest): {p3} beats/15s'
        )
        
        # Calculate results using ruffier module
        index_text, result_text = ruffier_test(p1, p2, p3, age)
        
        # Display results
        self.index_label.text = index_text
        self.result_label.text = result_text
        
        # Color code based on result
        if 'EXCELLENT' in result_text or 'GOOD' in result_text:
            self.result_label.color = COLORS['secondary']  # Green
        elif 'AVERAGE' in result_text:
            self.result_label.color = COLORS['accent']  # Purple
        else:
            self.result_label.color = COLORS['warning']  # Red
    
    def restart_test(self, instance):
        """Reset the test and go back to intro screen."""
        app = App.get_running_app()
        
        # Reset all stored values
        app.user_age = 0
        app.pulse1 = 0
        app.pulse2 = 0
        app.pulse3 = 0
        
        # Navigate back to intro
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current = 'intro'


# ============================================================================
# MAIN APPLICATION CLASS
# ============================================================================
class RuffierTestApp(App):
    """
    Main application class for the Ruffier Test.
    
    This class sets up the screen manager and handles data storage
    between screens.
    """
    
    def __init__(self, **kwargs):
        super(RuffierTestApp, self).__init__(**kwargs)
        
        # Initialize data storage for test values
        self.user_age = 0
        self.pulse1 = 0  # Pulse before exercise
        self.pulse2 = 0  # Pulse right after exercise
        self.pulse3 = 0  # Pulse after rest
    
    def build(self):
        """
        Build and return the main widget tree.
        
        Creates the ScreenManager and adds all screens to it.
        """
        # Create the screen manager
        sm = ScreenManager()
        
        # Add all screens
        sm.add_widget(IntroScreen(name='intro'))
        sm.add_widget(Pulse1Screen(name='pulse1'))
        sm.add_widget(SquatScreen(name='squats'))
        sm.add_widget(Pulse2Screen(name='pulse2'))
        sm.add_widget(ResultScreen(name='result'))
        
        return sm


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================
if __name__ == '__main__':
    # Create and run the application
    RuffierTestApp().run()
