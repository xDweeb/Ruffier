"""
seconds.py - Countdown Timer Module for the Ruffier Test App

This module provides a countdown timer widget (Seconds class) that displays
a countdown from a specified number of seconds. It's used during pulse
measurement phases when the user needs to count their heartbeats for 15 seconds.

The timer updates every second and can call a callback function when it reaches zero.
"""

from kivy.uix.label import Label
from kivy.clock import Clock


class Seconds(Label):
    """
    A Label widget that displays a countdown timer.
    
    This class extends Kivy's Label to show a countdown from a specified
    number of seconds. When the countdown reaches zero, it can trigger
    a callback function (useful for automatic screen transitions).
    
    Attributes:
        total (int): The starting number for the countdown
        time_left (int): Current remaining seconds
        callback (function): Optional function to call when timer ends
        event (ClockEvent): Reference to the scheduled clock event
    
    Usage:
        timer = Seconds(total=15)
        timer.start()
    """
    
    def __init__(self, total=15, callback=None, **kwargs):
        """
        Initialize the Seconds timer widget.
        
        Parameters:
            total (int): Number of seconds to count down from (default: 15)
            callback (function): Optional function to call when timer ends
            **kwargs: Additional keyword arguments passed to Label
        """
        # Call parent Label constructor
        super(Seconds, self).__init__(**kwargs)
        
        # Store the total countdown time
        self.total = total
        
        # Current time remaining (starts at total)
        self.time_left = total
        
        # Callback function to execute when timer finishes
        self.callback = callback
        
        # Reference to the scheduled clock event (for cancellation)
        self.event = None
        
        # Set the initial display text
        self.text = str(self.total)
        
        # Style the timer label (large, centered text)
        self.font_size = '60sp'
        self.halign = 'center'
        self.valign = 'middle'
    
    def restart(self, total=None, callback=None):
        """
        Reset and restart the timer with a new value.
        
        This method stops any running timer, resets to the new total,
        and prepares for a new countdown.
        
        Parameters:
            total (int): New countdown value (if None, uses previous total)
            callback (function): New callback function (if None, uses previous)
        """
        # Stop any currently running timer
        self.stop()
        
        # Update total if a new value was provided
        if total is not None:
            self.total = total
        
        # Update callback if a new one was provided
        if callback is not None:
            self.callback = callback
        
        # Reset time remaining to the total
        self.time_left = self.total
        
        # Update the display
        self.text = str(self.time_left)
    
    def start(self):
        """
        Start the countdown timer.
        
        This method schedules the timer to update every second.
        The countdown will automatically stop when it reaches zero.
        """
        # Cancel any existing timer before starting a new one
        self.stop()
        
        # Reset time to total
        self.time_left = self.total
        self.text = str(self.time_left)
        
        # Schedule the change method to be called every 1 second
        # Clock.schedule_interval returns an event object we can use to cancel
        self.event = Clock.schedule_interval(self.change, 1)
    
    def stop(self):
        """
        Stop the countdown timer.
        
        This method cancels any scheduled timer updates.
        """
        if self.event is not None:
            self.event.cancel()
            self.event = None
    
    def change(self, dt):
        """
        Update the timer (called every second by Clock).
        
        This method decrements the time, updates the display,
        and checks if the countdown has finished.
        
        Parameters:
            dt (float): Delta time since last call (provided by Clock)
        
        Returns:
            bool: False to stop the clock scheduling, True to continue
        """
        # Decrement the time remaining
        self.time_left -= 1
        
        # Update the display text
        self.text = str(self.time_left)
        
        # Check if we've reached zero
        if self.time_left <= 0:
            # Stop the timer
            self.stop()
            
            # Call the callback function if one was provided
            if self.callback is not None:
                self.callback()
            
            # Return False to stop the clock (safety measure)
            return False
        
        # Return True to continue the countdown
        return True


# ============================================================================
# TEST CODE (runs only when file is executed directly)
# ============================================================================
if __name__ == "__main__":
    # Simple test using Kivy App
    from kivy.app import App
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    
    class TestApp(App):
        def build(self):
            layout = BoxLayout(orientation='vertical')
            
            # Create a Seconds timer with 10 seconds
            self.timer = Seconds(total=10, callback=self.timer_done)
            
            # Create a start button
            start_btn = Button(text='Start Timer', size_hint_y=0.3)
            start_btn.bind(on_press=lambda x: self.timer.start())
            
            layout.add_widget(self.timer)
            layout.add_widget(start_btn)
            
            return layout
        
        def timer_done(self):
            print("Timer finished!")
            self.timer.text = "Done!"
    
    TestApp().run()