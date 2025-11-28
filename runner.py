"""
runner.py - Squat Animation Module for the Ruffier Test App

This module provides the Runner class which creates an animated figure
that moves up and down to guide the user through their squat exercises.
The animation uses Kivy's pos_hint animation for smooth movement.

The figure consists of simple shapes (circles and rectangles) to represent
a person doing squats, moving between standing and squatting positions.
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Rectangle, Line
from kivy.animation import Animation
from kivy.properties import NumericProperty


class StickFigure(Widget):
    """
    A widget that draws a simple stick figure.
    
    The stick figure consists of:
    - A circle for the head
    - A line for the body
    - Two lines for arms
    - Two lines for legs
    
    The figure's position can be animated to simulate squatting motion.
    """
    
    # Property to track the vertical offset (for animation)
    squat_offset = NumericProperty(0)
    
    def __init__(self, **kwargs):
        """
        Initialize the stick figure widget.
        """
        super(StickFigure, self).__init__(**kwargs)
        
        # Bind to size and position changes to redraw
        self.bind(pos=self.draw_figure, size=self.draw_figure)
        self.bind(squat_offset=self.draw_figure)
        
        # Initial draw
        self.draw_figure()
    
    def draw_figure(self, *args):
        """
        Draw the stick figure on the canvas.
        
        The figure is drawn relative to the widget's position and size.
        The squat_offset property moves the figure up/down for animation.
        """
        # Clear previous drawings
        self.canvas.clear()
        
        with self.canvas:
            # Set figure color (white)
            Color(1, 1, 1, 1)
            
            # Calculate center and dimensions
            cx = self.center_x
            cy = self.center_y + self.squat_offset
            
            # Head dimensions
            head_radius = min(self.width, self.height) * 0.08
            
            # Draw head (circle)
            Ellipse(
                pos=(cx - head_radius, cy + self.height * 0.25 - head_radius),
                size=(head_radius * 2, head_radius * 2)
            )
            
            # Body line (from neck to hip)
            body_top = cy + self.height * 0.25 - head_radius * 2
            body_bottom = cy - self.height * 0.05
            Line(points=[cx, body_top, cx, body_bottom], width=2)
            
            # Arms (from shoulders, spread outward)
            shoulder_y = body_top - self.height * 0.05
            arm_length = self.width * 0.15
            Line(points=[cx - arm_length, shoulder_y - 20, cx, shoulder_y, cx + arm_length, shoulder_y - 20], width=2)
            
            # Legs (from hip, spread downward)
            hip_y = body_bottom
            leg_length = self.height * 0.15
            foot_spread = self.width * 0.1
            
            # Left leg
            Line(points=[cx, hip_y, cx - foot_spread, hip_y - leg_length], width=2)
            # Right leg
            Line(points=[cx, hip_y, cx + foot_spread, hip_y - leg_length], width=2)


class Runner(BoxLayout):
    """
    A BoxLayout container that holds and animates a stick figure for squats.
    
    This class manages the squat animation by moving the stick figure
    up and down using Kivy's Animation system. The animation timing
    is synchronized with the squat counter.
    
    Attributes:
        figure (StickFigure): The animated stick figure widget
        going_down (bool): Tracks animation direction
        animation (Animation): Current animation object
        total_squats (int): Number of squats to perform
        squat_duration (float): Duration of one squat cycle (up + down)
    
    Usage:
        runner = Runner()
        runner.start()  # Start the squat animation
    """
    
    def __init__(self, total_squats=30, total_time=45, **kwargs):
        """
        Initialize the Runner animation container.
        
        Parameters:
            total_squats (int): Number of squats to perform (default: 30)
            total_time (int): Total time in seconds for all squats (default: 45)
            **kwargs: Additional keyword arguments passed to BoxLayout
        """
        super(Runner, self).__init__(**kwargs)
        
        # Calculate timing: each squat has a down phase and an up phase
        # Time per squat = total_time / total_squats
        self.total_squats = total_squats
        self.total_time = total_time
        self.squat_duration = total_time / total_squats  # seconds per squat
        
        # Animation state tracking
        self.going_down = True
        self.current_squat = 0
        self.animation = None
        self.is_running = False
        
        # Create the stick figure
        self.figure = StickFigure()
        self.add_widget(self.figure)
        
        # Callback function called after each squat
        self.on_squat_callback = None
    
    def start(self, callback=None):
        """
        Start the squat animation sequence.
        
        Parameters:
            callback (function): Optional function to call after each squat
        """
        # Stop any existing animation
        self.stop()
        
        # Reset state
        self.going_down = True
        self.current_squat = 0
        self.is_running = True
        self.on_squat_callback = callback
        
        # Start with the first down movement
        self.animate_down()
    
    def stop(self):
        """
        Stop the squat animation.
        """
        self.is_running = False
        if self.animation is not None:
            self.animation.cancel(self.figure)
            self.animation = None
        
        # Reset figure position
        self.figure.squat_offset = 0
    
    def animate_down(self, *args):
        """
        Animate the figure moving down (squatting).
        
        The figure moves down by changing the squat_offset property.
        """
        if not self.is_running:
            return
        
        # Calculate the downward offset (negative value moves down)
        down_offset = -self.figure.height * 0.15
        
        # Create animation for going down (half the squat duration)
        half_duration = self.squat_duration / 2
        self.animation = Animation(squat_offset=down_offset, duration=half_duration)
        
        # When down animation completes, start up animation
        self.animation.bind(on_complete=self.animate_up)
        
        # Start the animation
        self.animation.start(self.figure)
    
    def animate_up(self, *args):
        """
        Animate the figure moving up (standing).
        
        When the figure returns to standing position, one squat is complete.
        """
        if not self.is_running:
            return
        
        # Create animation for going up (half the squat duration)
        half_duration = self.squat_duration / 2
        self.animation = Animation(squat_offset=0, duration=half_duration)
        
        # When up animation completes, count the squat and continue
        self.animation.bind(on_complete=self.on_squat_complete)
        
        # Start the animation
        self.animation.start(self.figure)
    
    def on_squat_complete(self, *args):
        """
        Called when one complete squat (down + up) is finished.
        
        This method increments the squat counter, calls the callback,
        and starts the next squat if we haven't finished all squats.
        """
        if not self.is_running:
            return
        
        # Increment squat counter
        self.current_squat += 1
        
        # Call the callback function if provided
        if self.on_squat_callback is not None:
            self.on_squat_callback()
        
        # Check if we should continue with more squats
        if self.current_squat < self.total_squats:
            # Start the next squat
            self.animate_down()
        else:
            # All squats complete
            self.is_running = False


# ============================================================================
# TEST CODE (runs only when file is executed directly)
# ============================================================================
if __name__ == "__main__":
    from kivy.app import App
    from kivy.uix.button import Button
    from kivy.uix.label import Label
    
    class TestApp(App):
        def build(self):
            layout = BoxLayout(orientation='vertical')
            
            # Create runner with 5 squats in 10 seconds for testing
            self.runner = Runner(total_squats=5, total_time=10)
            self.runner.size_hint_y = 0.7
            
            # Counter label
            self.counter = Label(text='Squats: 0', font_size='24sp', size_hint_y=0.15)
            self.squat_count = 0
            
            # Start button
            start_btn = Button(text='Start Animation', size_hint_y=0.15)
            start_btn.bind(on_press=self.start_animation)
            
            layout.add_widget(self.runner)
            layout.add_widget(self.counter)
            layout.add_widget(start_btn)
            
            return layout
        
        def start_animation(self, instance):
            self.squat_count = 0
            self.counter.text = 'Squats: 0'
            self.runner.start(callback=self.on_squat)
        
        def on_squat(self):
            self.squat_count += 1
            self.counter.text = f'Squats: {self.squat_count}'
    
    TestApp().run()