"""
sits.py - Squat Counter Module for the Ruffier Test App

This module provides the Sits class, a Label widget that counts and displays
the number of squats performed. It works in conjunction with the Runner
animation class to track progress during the exercise phase.

The counter displays the current squat number out of the total required
(e.g., "15 / 30").
"""

from kivy.uix.label import Label


class Sits(Label):
    """
    A Label widget that displays the squat count.
    
    This class extends Kivy's Label to show the current progress
    of squat exercises in the format "current / total".
    
    Attributes:
        total (int): Total number of squats to perform
        count (int): Current number of completed squats
        callback (function): Optional function to call when all squats are done
    
    Usage:
        counter = Sits(total=30)
        counter.next()  # Increment the count by 1
    """
    
    def __init__(self, total=30, callback=None, **kwargs):
        """
        Initialize the Sits counter widget.
        
        Parameters:
            total (int): Total number of squats to perform (default: 30)
            callback (function): Optional function to call when finished
            **kwargs: Additional keyword arguments passed to Label
        """
        # Call parent Label constructor
        super(Sits, self).__init__(**kwargs)
        
        # Store the total squat count
        self.total = total
        
        # Current count starts at 0
        self.count = 0
        
        # Callback function when all squats are complete
        self.callback = callback
        
        # Set initial display text
        self.update_text()
        
        # Style the counter label
        self.font_size = '48sp'
        self.halign = 'center'
        self.valign = 'middle'
        self.bold = True
    
    def update_text(self):
        """
        Update the display text to show current progress.
        
        Format: "current / total" (e.g., "15 / 30")
        """
        self.text = f"{self.count} / {self.total}"
    
    def next(self, *args):
        """
        Increment the squat counter by one.
        
        This method is called each time a squat is completed.
        When the count reaches the total, the callback is triggered.
        
        Parameters:
            *args: Ignored (allows this to be used as a callback)
        """
        # Increment the count (but don't exceed total)
        if self.count < self.total:
            self.count += 1
            
            # Update the display
            self.update_text()
            
            # Check if we've completed all squats
            if self.count >= self.total:
                # Call the completion callback if provided
                if self.callback is not None:
                    self.callback()
    
    def reset(self, total=None, callback=None):
        """
        Reset the counter to start a new exercise session.
        
        Parameters:
            total (int): New total (if None, uses previous total)
            callback (function): New callback (if None, uses previous)
        """
        # Update total if a new value was provided
        if total is not None:
            self.total = total
        
        # Update callback if a new one was provided
        if callback is not None:
            self.callback = callback
        
        # Reset count to zero
        self.count = 0
        
        # Update the display
        self.update_text()
    
    def is_complete(self):
        """
        Check if all squats have been completed.
        
        Returns:
            bool: True if count >= total, False otherwise
        """
        return self.count >= self.total


# ============================================================================
# TEST CODE (runs only when file is executed directly)
# ============================================================================
if __name__ == "__main__":
    from kivy.app import App
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    
    class TestApp(App):
        def build(self):
            layout = BoxLayout(orientation='vertical')
            
            # Create a Sits counter with 10 squats for testing
            self.counter = Sits(total=10, callback=self.all_done)
            
            # Create a button to simulate squats
            squat_btn = Button(text='Do a Squat!', size_hint_y=0.3)
            squat_btn.bind(on_press=lambda x: self.counter.next())
            
            # Create a reset button
            reset_btn = Button(text='Reset', size_hint_y=0.2)
            reset_btn.bind(on_press=lambda x: self.counter.reset())
            
            layout.add_widget(self.counter)
            layout.add_widget(squat_btn)
            layout.add_widget(reset_btn)
            
            return layout
        
        def all_done(self):
            print("All squats completed!")
            self.counter.text = "DONE!"
    
    TestApp().run()