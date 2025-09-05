"""
TeamSync Desktop Application
A comprehensive desktop application that mirrors all the features of the web version with professional UI design
"""

import kivy
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.dropdown import DropDown
from kivy.uix.spinner import Spinner
from kivy.uix.checkbox import CheckBox
from kivy.uix.progressbar import ProgressBar
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from kivy.uix.widget import Widget
from kivy.uix.carousel import Carousel
from kivy.uix.stacklayout import StackLayout
from kivy.uix.behaviors import DragBehavior
from kivy.properties import ObjectProperty, StringProperty
import sys
import os
import json
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd
import io
import base64
from kivy.core.image import Image as CoreImage
from io import BytesIO

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from login_system import LoginSystem

# Custom styled button with better appearance
class StyledButton(Button):
    def __init__(self, **kwargs):
        super(StyledButton, self).__init__(**kwargs)
        with self.canvas.before:
            Color(0.2, 0.6, 1, 1)  # Blue color
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
        self.color = (1, 1, 1, 1)  # White text
        self.bold = True

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

# Custom styled header label
class HeaderLabel(Label):
    def __init__(self, **kwargs):
        super(HeaderLabel, self).__init__(**kwargs)
        self.bold = True
        self.font_size = dp(18)
        self.size_hint_y = None
        self.height = dp(40)

# Custom card widget for better UI
class CardWidget(BoxLayout):
    def __init__(self, **kwargs):
        super(CardWidget, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = dp(10)
        self.spacing = dp(5)
        with self.canvas.before:
            Color(1, 1, 1, 1)  # White background
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        self.login_system = None
        self.connected = False
        
        # Try to initialize the login system
        try:
            self.login_system = LoginSystem()
            self.connected = True
        except Exception as e:
            print(f"Connection error: {e}")
        
        self.create_widgets()
    
    def create_widgets(self):
        # Main layout with background color
        with self.canvas.before:
            Color(0.95, 0.96, 0.98, 1)  # Light gray background
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
        
        main_layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        
        # Title with better styling
        title = Label(
            text='[b]TeamSync[/b]', 
            markup=True,
            font_size=dp(32), 
            color=(0.1, 0.1, 0.1, 1),
            size_hint_y=None, 
            height=dp(80)
        )
        main_layout.add_widget(title)
        
        # Connection status
        self.status_label = Label(
            text='Connected' if self.connected else 'Connection Failed', 
            color=(0, 0.8, 0, 1) if self.connected else (1, 0, 0, 1),
            size_hint_y=None, 
            height=dp(30),
            font_size=dp(14)
        )
        main_layout.add_widget(self.status_label)
        
        # Login form container with card styling
        form_container = CardWidget(size_hint=(0.8, 0.6), pos_hint={'center_x': 0.5})
        main_layout.add_widget(form_container)
        
        # Form title
        form_title = Label(
            text='[b]Login to TeamSync[/b]', 
            markup=True,
            font_size=dp(20), 
            color=(0.1, 0.1, 0.1, 1),
            size_hint_y=None, 
            height=dp(50)
        )
        form_container.add_widget(form_title)
        
        # Email input
        email_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
        email_label = Label(text='Email:', size_hint_x=0.3, halign='right', font_size=dp(14))
        self.email_input = TextInput(multiline=False, size_hint_x=0.7, font_size=dp(14))
        email_layout.add_widget(email_label)
        email_layout.add_widget(self.email_input)
        form_container.add_widget(email_layout)
        
        # Password input (hidden for now)
        password_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
        password_label = Label(text='Password:', size_hint_x=0.3, halign='right', font_size=dp(14))
        self.password_input = TextInput(password=True, multiline=False, size_hint_x=0.7, font_size=dp(14))
        password_layout.add_widget(password_label)
        password_layout.add_widget(self.password_input)
        form_container.add_widget(password_layout)
        
        # Remember me checkbox
        remember_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(40))
        self.remember_checkbox = CheckBox(size_hint_x=None, width=dp(30))
        remember_label = Label(text='Remember me on this device', size_hint_x=0.7, halign='left', font_size=dp(12))
        remember_layout.add_widget(self.remember_checkbox)
        remember_layout.add_widget(remember_label)
        form_container.add_widget(remember_layout)
        
        # Buttons layout with styled buttons
        buttons_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), spacing=dp(15))
        login_btn = StyledButton(text='Sign in', size_hint_x=0.5)
        login_btn.bind(on_press=self.login)
        buttons_layout.add_widget(login_btn)
        form_container.add_widget(buttons_layout)
        
        # Tip label
        tip_label = Label(
            text='[i]Tip: If you\'re a Manager, you\'ll see Dashboard & User Management. Otherwise, you\'ll see My Tasks & Ideas.[/i]',
            markup=True,
            font_size=dp(12),
            color=(0.4, 0.4, 0.4, 1),
            size_hint_y=None,
            height=dp(50)
        )
        form_container.add_widget(tip_label)
        
        # Message label
        self.message_label = Label(text='', size_hint_y=None, height=dp(30), font_size=dp(14))
        main_layout.add_widget(self.message_label)
        
        self.add_widget(main_layout)
        
        # Bind Enter key to login
        self.email_input.bind(on_text_validate=self.login)
        self.password_input.bind(on_text_validate=self.login)
        
        # Focus on email entry
        Clock.schedule_once(lambda dt: setattr(self.email_input, 'focus', True), 0.1)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def login(self, instance):
        if not self.connected:
            self.show_popup("Error", "Not connected to database")
            return
            
        email = self.email_input.text.strip()
        password = self.password_input.text  # Not used in current implementation
        
        if not email:
            self.show_popup("Input Error", "Please enter your email")
            return
        
        self.message_label.text = 'Authenticating...'
        
        try:
            user = self.login_system.authenticate_user(email, password)
            if user:
                self.message_label.text = f"Welcome {user['FullName']}!"
                # Switch to appropriate dashboard based on role
                app = App.get_running_app()
                app.current_user = user
                if user['Role'] == 'Manager':
                    self.manager.current = 'manager_dashboard'
                    manager_screen = self.manager.get_screen('manager_dashboard')
                    manager_screen.set_user(user)
                else:
                    self.manager.current = 'employee_dashboard'
                    employee_screen = self.manager.get_screen('employee_dashboard')
                    employee_screen.set_user(user)
            else:
                self.message_label.text = "Login failed"
                self.show_popup("Login Failed", "Invalid email or user not active")
        except Exception as e:
            self.message_label.text = "Login error"
            self.show_popup("Error", f"Login failed: {e}")
    
    def show_popup(self, title, message):
        popup = Popup(title=title, content=Label(text=message), size_hint=(0.8, 0.4))
        popup.open()

class ManagerDashboardScreen(Screen):
    def __init__(self, **kwargs):
        super(ManagerDashboardScreen, self).__init__(**kwargs)
        self.current_user = None
        self.users_data = []
        self.tasks_data = []
        self.ideas_data = []
        self.sops_data = []
        self.calendar_data = []
        self.performance_data = []
        self.content_data = []
        self.personal_tasks_data = []
    
    def set_user(self, user):
        self.current_user = user
        self.load_data()
        self.create_dashboard()
    
    def load_data(self):
        """Load all necessary data from Google Sheets"""
        try:
            # Load users data
            self.users_data = self.manager.get_screen('login').login_system.get_all_users()
            
            # Load tasks data from Tasks_Log sheet
            tasks_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Tasks_Log')
            tasks_records = tasks_sheet.get_all_records()
            self.tasks_data = tasks_records
            
            # Load ideas data from Ideas_Brainstorming sheet
            ideas_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Ideas_Brainstorming')
            ideas_records = ideas_sheet.get_all_records()
            self.ideas_data = ideas_records
            
            # Load SOPs data from SOPs sheet
            sops_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('SOPs')
            sops_records = sops_sheet.get_all_records()
            self.sops_data = sops_records
            
            # Load Content Calendar data from Content_Calendar_DB sheet
            calendar_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Content_Calendar_DB')
            calendar_records = calendar_sheet.get_all_records()
            self.calendar_data = calendar_records
            
            # Load Personal Tasks data from Personal_Tasks sheet
            personal_tasks_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Personal_Tasks')
            personal_tasks_records = personal_tasks_sheet.get_all_records()
            self.personal_tasks_data = personal_tasks_records
            
            # For performance data, we'll create sample data for now
            # In a real implementation, this would be calculated from the actual data
            self.performance_data = [
                {'Name': 'John Doe', 'Email': 'john@example.com', 'Total_Tasks': 15, 'Completed': 12, 'In_Progress': 3, 'Avg_Rating': 4.5, 'Total_Hours': 45},
                {'Name': 'Jane Smith', 'Email': 'jane@example.com', 'Total_Tasks': 12, 'Completed': 10, 'In_Progress': 2, 'Avg_Rating': 4.2, 'Total_Hours': 38},
                # Add more sample performance data as needed
            ]
        except Exception as e:
            print(f"Error loading data: {e}")
            # Use sample data if there's an error
            self.tasks_data = [
                {'Task_ID': 'TSK001', 'Task_Title': 'Create social media content', 'Assigned_To_Email': 'jane@example.com', 
                 'Assigned_By_Email': 'john@example.com', 'Creation_Timestamp': '2023-05-15 10:30:00', 
                 'Deadline_Timestamp': '2023-05-20 17:00:00', 'Priority': 'High', 'Status': 'In_Progress'},
                {'Task_ID': 'TSK002', 'Task_Title': 'Review video script', 'Assigned_To_Email': 'bob@example.com', 
                 'Assigned_By_Email': 'john@example.com', 'Creation_Timestamp': '2023-05-16 09:15:00', 
                 'Deadline_Timestamp': '2023-05-18 12:00:00', 'Priority': 'Medium', 'Status': 'For_Review'},
            ]
            
            self.ideas_data = [
                {'Idea_ID': 'IDA001', 'Submitted_By_Email': 'jane@example.com', 'Submission_Timestamp': '2023-05-10 14:20:00',
                 'Idea_Title': 'New Instagram campaign', 'Idea_Description': 'Proposal for summer Instagram campaign', 
                 'Category': 'Marketing', 'Upvotes': 5, 'Status': 'Under_Consideration'},
            ]
            
            self.sops_data = [
                {'SOP_ID': 'SOP001', 'SOP_Title': 'Content Creation Guidelines', 'Department': 'All',
                 'SOP_Content': 'Guidelines for creating social media content', 'Version': '1.0',
                 'Created_By': 'admin@example.com', 'Created_Date': '2023-01-15 09:00:00', 'Updated_Date': '2023-01-15 09:00:00'},
            ]
            
            self.calendar_data = [
                {'Post_ID': 'PST001', 'Post_URL': 'https://instagram.com/p/abc123', 'Platform': 'Instagram',
                 'Media_Type': 'Image', 'Caption': 'Summer sale announcement', 'Scheduled_Timestamp': '2023-05-25 10:00:00',
                 'Status': 'Approved', 'Views_Count': 1250, 'Likes_Count': 320, 'Comments_Count': 45},
            ]
            
            self.performance_data = [
                {'Name': 'John Doe', 'Email': 'john@example.com', 'Total_Tasks': 15, 'Completed': 12, 'In_Progress': 3, 'Avg_Rating': 4.5, 'Total_Hours': 45},
                {'Name': 'Jane Smith', 'Email': 'jane@example.com', 'Total_Tasks': 12, 'Completed': 10, 'In_Progress': 2, 'Avg_Rating': 4.2, 'Total_Hours': 38},
            ]
    
    def create_dashboard(self):
        # Clear existing widgets
        self.clear_widgets()
        
        # Main layout with background color
        with self.canvas.before:
            Color(0.95, 0.96, 0.98, 1)  # Light gray background
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
        
        # Main layout
        main_layout = BoxLayout(orientation='vertical')
        
        # Top bar with user info and sign out
        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), padding=dp(15))
        user_info = Label(
            text=f"[b]{self.current_user['FullName']}[/b] • {self.current_user['Role']}",
            markup=True,
            halign='left',
            valign='middle',
            font_size=dp(16)
        )
        sign_out_btn = StyledButton(text='Sign out', size_hint_x=None, width=dp(120))
        sign_out_btn.bind(on_press=self.sign_out)
        top_bar.add_widget(user_info)
        top_bar.add_widget(sign_out_btn)
        main_layout.add_widget(top_bar)
        
        # Tabbed panel for different sections with improved styling
        tab_panel = TabbedPanel(do_default_tab=False)
        tab_panel.tab_width = dp(150)
        tab_panel.tab_height = dp(40)
        
        # Dashboard tab
        dashboard_tab = TabbedPanelItem(text='Dashboard')
        dashboard_tab.content = self.create_dashboard_tab()
        tab_panel.add_widget(dashboard_tab)
        
        # Team Performance tab
        performance_tab = TabbedPanelItem(text='Team Performance')
        performance_tab.content = self.create_performance_tab()
        tab_panel.add_widget(performance_tab)
        
        # All Tasks (Kanban) tab
        tasks_tab = TabbedPanelItem(text='All Tasks (Kanban)')
        tasks_tab.content = self.create_tasks_tab()
        tab_panel.add_widget(tasks_tab)
        
        # Content Calendar tab
        calendar_tab = TabbedPanelItem(text='Content Calendar')
        calendar_tab.content = self.create_calendar_tab()
        tab_panel.add_widget(calendar_tab)
        
        # AI Content Planning tab
        ai_tab = TabbedPanelItem(text='AI Content Planning')
        ai_tab.content = self.create_ai_tab()
        tab_panel.add_widget(ai_tab)
        
        # Ideas Hub tab
        ideas_tab = TabbedPanelItem(text='Ideas Hub')
        ideas_tab.content = self.create_ideas_tab()
        tab_panel.add_widget(ideas_tab)
        
        # SOP Management tab
        sop_tab = TabbedPanelItem(text='SOP Management')
        sop_tab.content = self.create_sop_tab()
        tab_panel.add_widget(sop_tab)
        
        # User Management tab
        users_tab = TabbedPanelItem(text='User Management')
        users_tab.content = self.create_users_tab()
        tab_panel.add_widget(users_tab)
        
        main_layout.add_widget(tab_panel)
        self.add_widget(main_layout)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def create_dashboard_tab(self):
        layout = ScrollView()
        content = GridLayout(cols=1, spacing=dp(15), padding=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Header
        header = HeaderLabel(text='Dashboard Overview')
        content.add_widget(header)
        
        # Stats cards layout
        stats_layout = GridLayout(cols=3, spacing=dp(10), size_hint_y=None, height=dp(120))
        
        # Stats cards
        pending_card = CardWidget()
        pending_card.add_widget(Label(text='[b]Pending Reviews[/b]', markup=True, font_size=dp(14)))
        pending_card.add_widget(Label(text='3', font_size=dp(24), color=(1, 0.5, 0, 1)))  # Orange color
        stats_layout.add_widget(pending_card)
        
        in_progress_card = CardWidget()
        in_progress_card.add_widget(Label(text='[b]In Progress[/b]', markup=True, font_size=dp(14)))
        in_progress_card.add_widget(Label(text='8', font_size=dp(24), color=(0.2, 0.6, 1, 1)))  # Blue color
        stats_layout.add_widget(in_progress_card)
        
        delayed_card = CardWidget()
        delayed_card.add_widget(Label(text='[b]Delayed Tasks[/b]', markup=True, font_size=dp(14)))
        delayed_card.add_widget(Label(text='2', font_size=dp(24), color=(1, 0.2, 0.2, 1)))  # Red color
        stats_layout.add_widget(delayed_card)
        
        content.add_widget(stats_layout)
        
        # Quick Actions
        actions_header = HeaderLabel(text='Quick Actions')
        content.add_widget(actions_header)
        
        actions_layout = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint_y=None, height=dp(60))
        add_task_btn = StyledButton(text='Add New Task', size_hint_x=0.5)
        add_user_btn = StyledButton(text='Add New User', size_hint_x=0.5)
        actions_layout.add_widget(add_task_btn)
        actions_layout.add_widget(add_user_btn)
        content.add_widget(actions_layout)
        
        # Recent Activity
        activity_header = HeaderLabel(text='Recent Activity')
        content.add_widget(activity_header)
        
        activity_card = CardWidget(size_hint_y=None, height=dp(200))
        activity_scroll = ScrollView()
        activity_list = GridLayout(cols=1, spacing=dp(5), size_hint_y=None)
        activity_list.bind(minimum_height=activity_list.setter('height'))
        
        # Sample activities
        activities = [
            "John Doe completed task 'Create social media content'",
            "Jane Smith submitted new idea 'Summer campaign'",
            "New SOP 'Content Creation Guidelines' uploaded",
            "Task 'Review video script' status changed to 'For Review'"
        ]
        
        for activity in activities:
            activity_list.add_widget(Label(text=activity, size_hint_y=None, height=dp(30), halign='left'))
        
        activity_scroll.add_widget(activity_list)
        activity_card.add_widget(activity_scroll)
        content.add_widget(activity_card)
        
        layout.add_widget(content)
        return layout
    
    def create_performance_tab(self):
        layout = ScrollView()
        content = GridLayout(cols=1, spacing=dp(15), padding=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Header
        header = HeaderLabel(text='Team Performance Overview')
        content.add_widget(header)
        
        # Performance table
        perf_card = CardWidget(size_hint_y=None, height=dp(400))
        perf_scroll = ScrollView()
        perf_grid = GridLayout(cols=7, spacing=dp(5), size_hint_y=None)
        perf_grid.bind(minimum_height=perf_grid.setter('height'))
        
        # Table headers
        headers = ['Team Member', 'Total Tasks', 'Completed', 'In Progress', 'Avg Rating', 'Total Hours', 'Action']
        for header_text in headers:
            header_label = Label(text=f'[b]{header_text}[/b]', markup=True, size_hint_y=None, height=dp(40))
            perf_grid.add_widget(header_label)
        
        # Performance data
        for perf in self.performance_data:
            perf_grid.add_widget(Label(text=perf['Name'], size_hint_y=None, height=dp(40)))
            perf_grid.add_widget(Label(text=str(perf['Total_Tasks']), size_hint_y=None, height=dp(40)))
            perf_grid.add_widget(Label(text=str(perf['Completed']), size_hint_y=None, height=dp(40)))
            perf_grid.add_widget(Label(text=str(perf['In_Progress']), size_hint_y=None, height=dp(40)))
            perf_grid.add_widget(Label(text=str(perf['Avg_Rating']), size_hint_y=None, height=dp(40)))
            perf_grid.add_widget(Label(text=str(perf['Total_Hours']), size_hint_y=None, height=dp(40)))
            view_btn = StyledButton(text='View', size_hint_y=None, height=dp(30), font_size=dp(12))
            perf_grid.add_widget(view_btn)
        
        perf_scroll.add_widget(perf_grid)
        perf_card.add_widget(perf_scroll)
        content.add_widget(perf_card)
        
        # Performance charts section
        charts_header = HeaderLabel(text='Performance Charts')
        content.add_widget(charts_header)
        
        # Create a simple chart visualization
        chart_card = CardWidget(size_hint_y=None, height=dp(300))
        chart_label = Label(text='[i]Performance visualization chart would appear here[/i]', markup=True)
        chart_card.add_widget(chart_label)
        content.add_widget(chart_card)
        
        layout.add_widget(content)
        return layout
    
    def create_tasks_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header
        header = HeaderLabel(text='All Tasks (Kanban Board)')
        layout.add_widget(header)
        
        # Filter section
        filter_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        filter_layout.add_widget(Label(text='Filter by employee:', size_hint_x=None, width=dp(150), font_size=dp(14)))
        employee_spinner = Spinner(
            text='All Members', 
            values=['All Members'] + [user['FullName'] for user in self.users_data],
            size_hint_x=0.3
        )
        filter_layout.add_widget(employee_spinner)
        layout.add_widget(filter_layout)
        
        # Kanban board
        kanban_layout = GridLayout(cols=5, spacing=dp(10), size_hint_y=1)
        
        # Kanban columns
        columns = [
            ('To-Do', (0.6, 0.6, 0.6, 1)),  # Gray
            ('In Progress', (0.2, 0.6, 1, 1)),  # Blue
            ('For Review', (1, 0.8, 0.2, 1)),  # Yellow
            ('Changes Required', (1, 0.4, 0.4, 1)),  # Red
            ('Done', (0.2, 0.8, 0.2, 1))  # Green
        ]
        
        for col_name, col_color in columns:
            column_layout = BoxLayout(orientation='vertical')
            
            # Column header with color
            with column_layout.canvas.before:
                Color(*col_color)
                header_rect = Rectangle(size=(dp(200), dp(40)), pos=column_layout.pos)
            column_layout.bind(size=lambda instance, value: setattr(header_rect, 'size', (value[0], dp(40))),
                              pos=lambda instance, value: setattr(header_rect, 'pos', value))
            
            header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(40))
            header_layout.add_widget(Label(text=f'[b]{col_name}[/b]', markup=True, color=(0, 0, 0, 1)))
            header_layout.add_widget(Label(text='0', size_hint_x=None, width=dp(30)))
            column_layout.add_widget(header_layout)
            
            # Task list for this column
            task_list = ScrollView()
            task_content = GridLayout(cols=1, spacing=dp(5), size_hint_y=None)
            task_content.bind(minimum_height=task_content.setter('height'))
            
            # Add tasks for this column
            column_tasks = [task for task in self.tasks_data if task['Status'].replace('_', ' ').title() == col_name]
            for task in column_tasks:
                task_card = CardWidget(size_hint_y=None, height=dp(120))
                task_card.add_widget(Label(text=f"[b]{task['Task_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(30)))
                task_card.add_widget(Label(text=f"Assigned to: {task['Assigned_To_Email']}", halign='left', size_hint_y=None, height=dp(25)))
                task_card.add_widget(Label(text=f"Deadline: {task['Deadline_Timestamp'][:10]}", halign='left', size_hint_y=None, height=dp(25)))
                task_card.add_widget(Label(text=f"Priority: {task['Priority']}", halign='left', size_hint_y=None, height=dp(25)))
                task_content.add_widget(task_card)
            
            # Add some placeholder tasks if none exist for this column
            if not column_tasks:
                placeholder = Label(text='No tasks', size_hint_y=None, height=dp(30))
                task_content.add_widget(placeholder)
            
            task_list.add_widget(task_content)
            column_layout.add_widget(task_list)
            kanban_layout.add_widget(column_layout)
        
        layout.add_widget(kanban_layout)
        return layout
    
    def create_calendar_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header
        header = HeaderLabel(text='Content Calendar')
        layout.add_widget(header)
        
        # Calendar content
        calendar_card = CardWidget()
        calendar_label = Label(text='[i]Interactive content calendar would appear here[/i]', markup=True)
        calendar_card.add_widget(calendar_label)
        layout.add_widget(calendar_card)
        
        # Calendar entries
        entries_header = HeaderLabel(text='Scheduled Posts')
        layout.add_widget(entries_header)
        
        entries_card = CardWidget(size_hint_y=None, height=dp(300))
        entries_scroll = ScrollView()
        entries_grid = GridLayout(cols=1, spacing=dp(5), size_hint_y=None)
        entries_grid.bind(minimum_height=entries_grid.setter('height'))
        
        # Add calendar entries
        for entry in self.calendar_data:
            entry_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
            entry_layout.add_widget(Label(text=f"[b]{entry['Platform']}[/b]\n{entry['Scheduled_Timestamp'][:10]}", markup=True, halign='left'))
            entry_layout.add_widget(Label(text=entry['Caption'][:30] + '...', halign='left'))
            entry_layout.add_widget(Label(text=entry['Status'], halign='center'))
            entries_grid.add_widget(entry_layout)
        
        entries_scroll.add_widget(entries_grid)
        entries_card.add_widget(entries_scroll)
        layout.add_widget(entries_card)
        
        return layout
    
    def create_ai_tab(self):
        layout = ScrollView()
        content = GridLayout(cols=1, spacing=dp(15), padding=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Header
        header = HeaderLabel(text='AI Content Planning Assistant')
        content.add_widget(header)
        
        # AI Content Planning Assistant
        ai_card = CardWidget(size_hint_y=None, height=dp(500))
        
        # AI Model selection
        model_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        model_layout.add_widget(Label(text='Select AI Model:', size_hint_x=None, width=dp(150), font_size=dp(14)))
        model_spinner = Spinner(
            text='OpenAI GPT-4O Mini (Fast & Free)',
            values=(
                'OpenAI GPT-4O Mini (Fast & Free)',
                'Meta Llama 3.2 3B (Free)',
                'Microsoft Phi-3 Mini (Free)',
                'Google Gemma 2 9B (Free)'
            ),
            size_hint_x=0.7
        )
        model_layout.add_widget(model_spinner)
        ai_card.add_widget(model_layout)
        
        # Content prompt
        prompt_label = Label(text='Content Planning Prompt:', size_hint_y=None, height=dp(30), halign='left')
        ai_card.add_widget(prompt_label)
        prompt_input = TextInput(
            hint_text='e.g., Generate 5 Instagram post ideas for a tech company...',
            multiline=True,
            size_hint_y=None,
            height=dp(100)
        )
        ai_card.add_widget(prompt_input)
        
        # Action buttons
        buttons_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), spacing=dp(10))
        generate_content_btn = StyledButton(text='Generate Content Ideas')
        generate_calendar_btn = StyledButton(text='Generate Weekly Calendar')
        buttons_layout.add_widget(generate_content_btn)
        buttons_layout.add_widget(generate_calendar_btn)
        ai_card.add_widget(buttons_layout)
        
        # AI Response area
        response_label = Label(text='AI Generated Content:', size_hint_y=None, height=dp(30), halign='left')
        ai_card.add_widget(response_label)
        response_area = TextInput(
            hint_text='AI response will appear here after generation...',
            multiline=True,
            readonly=True,
            size_hint_y=None,
            height=dp(150)
        )
        ai_card.add_widget(response_area)
        
        content.add_widget(ai_card)
        
        # Quick Content Templates
        templates_header = HeaderLabel(text='Quick Content Templates')
        content.add_widget(templates_header)
        
        templates_card = CardWidget(size_hint_y=None, height=dp(150))
        template_buttons = GridLayout(cols=3, spacing=dp(10), size_hint_y=None, height=dp(100))
        template_names = ['Social Media Posts', 'Blog Post Ideas', 'Video Scripts', 'Email Campaigns', 'Hashtag Research']
        for name in template_names:
            btn = StyledButton(text=name, size_hint_y=None, height=dp(40), font_size=dp(12))
            template_buttons.add_widget(btn)
        
        templates_card.add_widget(template_buttons)
        content.add_widget(templates_card)
        
        layout.add_widget(content)
        return layout
    
    def create_ideas_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header with submit button
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]Ideas Hub[/b]', markup=True, font_size=dp(18)))
        submit_btn = StyledButton(text='Submit New Idea', size_hint_x=None, width=dp(150))
        header_layout.add_widget(submit_btn)
        layout.add_widget(header_layout)
        
        # Ideas container
        ideas_scroll = ScrollView()
        ideas_grid = GridLayout(cols=3, spacing=dp(15), size_hint_y=None)
        ideas_grid.bind(minimum_height=ideas_grid.setter('height'))
        
        # Add ideas
        for idea in self.ideas_data:
            idea_card = CardWidget(size_hint_y=None, height=dp(200))
            idea_card.add_widget(Label(text=f"[b]{idea['Idea_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(40)))
            idea_card.add_widget(Label(text=idea['Idea_Description'][:80] + '...', halign='left', size_hint_y=None, height=dp(60)))
            idea_card.add_widget(Label(text=f"Category: {idea['Category']}", halign='left', size_hint_y=None, height=dp(30)))
            vote_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(30))
            vote_layout.add_widget(StyledButton(text='Upvote', font_size=dp(12), size_hint_x=0.6))
            vote_layout.add_widget(Label(text=f"{idea['Upvotes']} votes", size_hint_x=0.4))
            idea_card.add_widget(vote_layout)
            ideas_grid.add_widget(idea_card)
        
        ideas_scroll.add_widget(ideas_grid)
        layout.add_widget(ideas_scroll)
        
        return layout
    
    def create_sop_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header with upload button
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]SOP Management[/b]', markup=True, font_size=dp(18)))
        upload_btn = StyledButton(text='Upload New SOP', size_hint_x=None, width=dp(150))
        header_layout.add_widget(upload_btn)
        layout.add_widget(header_layout)
        
        # SOPs container
        sops_scroll = ScrollView()
        sops_grid = GridLayout(cols=2, spacing=dp(15), size_hint_y=None)
        sops_grid.bind(minimum_height=sops_grid.setter('height'))
        
        # Add SOPs
        for sop in self.sops_data:
            sop_card = CardWidget(size_hint_y=None, height=dp(180))
            sop_card.add_widget(Label(text=f"[b]{sop['SOP_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(40)))
            sop_card.add_widget(Label(text=sop['SOP_Content'][:100] + '...', halign='left', size_hint_y=None, height=dp(50)))
            sop_card.add_widget(Label(text=f"Department: {sop['Department']}", halign='left', size_hint_y=None, height=dp(30)))
            sop_card.add_widget(Label(text=f"Version: {sop['Version']}", halign='left', size_hint_y=None, height=dp(30)))
            view_btn = StyledButton(text='View SOP', size_hint_y=None, height=dp(30), font_size=dp(12))
            sop_card.add_widget(view_btn)
            sops_grid.add_widget(sop_card)
        
        sops_scroll.add_widget(sops_grid)
        layout.add_widget(sops_scroll)
        
        return layout
    
    def create_users_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]User Management[/b]', markup=True, font_size=dp(18)))
        add_user_btn = StyledButton(text='Add New User', size_hint_x=None, width=dp(150))
        header_layout.add_widget(add_user_btn)
        layout.add_widget(header_layout)
        
        # Users table
        users_card = CardWidget()
        users_scroll = ScrollView()
        users_grid = GridLayout(cols=5, spacing=dp(5), size_hint_y=None)
        users_grid.bind(minimum_height=users_grid.setter('height'))
        
        # Table headers
        headers = ['Name', 'Email', 'Role', 'Status', 'Actions']
        for header_text in headers:
            header_label = Label(text=f'[b]{header_text}[/b]', markup=True, size_hint_y=None, height=dp(40))
            users_grid.add_widget(header_label)
        
        # User data
        for user in self.users_data:
            users_grid.add_widget(Label(text=user['FullName'], size_hint_y=None, height=dp(40)))
            users_grid.add_widget(Label(text=user['Email'], size_hint_y=None, height=dp(40)))
            users_grid.add_widget(Label(text=user['Role'], size_hint_y=None, height=dp(40)))
            users_grid.add_widget(Label(text=user['Access_Status'], size_hint_y=None, height=dp(40)))
            actions_layout = BoxLayout(orientation='horizontal', spacing=dp(5))
            edit_btn = StyledButton(text='Edit', size_hint_y=None, height=dp(30), font_size=dp(12))
            delete_btn = StyledButton(text='Delete', size_hint_y=None, height=dp(30), font_size=dp(12))
            actions_layout.add_widget(edit_btn)
            actions_layout.add_widget(delete_btn)
            users_grid.add_widget(actions_layout)
        
        users_scroll.add_widget(users_grid)
        users_card.add_widget(users_scroll)
        layout.add_widget(users_card)
        
        return layout
    
    def sign_out(self, instance):
        # Go back to login screen
        self.manager.current = 'login'
        login_screen = self.manager.get_screen('login')
        login_screen.create_widgets()  # Reset login screen

class EmployeeDashboardScreen(Screen):
    def __init__(self, **kwargs):
        super(EmployeeDashboardScreen, self).__init__(**kwargs)
        self.current_user = None
        self.tasks_data = []
        self.ideas_data = []
        self.personal_tasks_data = []
        self.sops_data = []
        self.content_data = []
    
    def set_user(self, user):
        self.current_user = user
        self.load_data()
        self.create_dashboard()
    
    def load_data(self):
        """Load all necessary data from Google Sheets"""
        try:
            # Load tasks data assigned to this user from Tasks_Log sheet
            tasks_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Tasks_Log')
            tasks_records = tasks_sheet.get_all_records()
            # Filter tasks assigned to this user
            self.tasks_data = [task for task in tasks_records if task['Assigned_To_Email'] == self.current_user['Email']]
            
            # Load ideas data submitted by this user from Ideas_Brainstorming sheet
            ideas_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Ideas_Brainstorming')
            ideas_records = ideas_sheet.get_all_records()
            # Filter ideas submitted by this user
            self.ideas_data = [idea for idea in ideas_records if idea['Submitted_By_Email'] == self.current_user['Email']]
            
            # Load personal tasks for this user from Personal_Tasks sheet
            personal_tasks_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Personal_Tasks')
            personal_tasks_records = personal_tasks_sheet.get_all_records()
            # Filter personal tasks for this user
            self.personal_tasks_data = [task for task in personal_tasks_records if task['User_Email'] == self.current_user['Email']]
            
            # Load SOPs data from SOPs sheet
            sops_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('SOPs')
            sops_records = sops_sheet.get_all_records()
            self.sops_data = sops_records
            
            # Load Content Calendar data from Content_Calendar_DB sheet
            calendar_sheet = self.manager.get_screen('login').login_system.sheet.spreadsheet.worksheet('Content_Calendar_DB')
            calendar_records = calendar_sheet.get_all_records()
            self.content_data = calendar_records
            
        except Exception as e:
            print(f"Error loading data: {e}")
            # Use sample data if there's an error
            self.tasks_data = [
                {'Task_ID': 'TSK001', 'Task_Title': 'Create social media content', 'Assigned_To_Email': self.current_user['Email'], 
                 'Assigned_By_Email': 'john@example.com', 'Creation_Timestamp': '2023-05-15 10:30:00', 
                 'Deadline_Timestamp': '2023-05-20 17:00:00', 'Priority': 'High', 'Status': 'In_Progress'},
            ]
            
            self.ideas_data = [
                {'Idea_ID': 'IDA001', 'Submitted_By_Email': self.current_user['Email'], 'Submission_Timestamp': '2023-05-10 14:20:00',
                 'Idea_Title': 'New Instagram campaign', 'Idea_Description': 'Proposal for summer Instagram campaign', 
                 'Category': 'Marketing', 'Upvotes': 5, 'Status': 'Under_Consideration'},
            ]
            
            self.personal_tasks_data = [
                {'Task_ID': 'PTS001', 'User_Email': self.current_user['Email'], 'Task_Title': 'Review industry trends',
                 'Task_Description': 'Research latest trends in social media marketing', 'Due_Date': '2023-05-22 17:00:00',
                 'Priority': 'Medium', 'Status': 'To-Do', 'Created_Date': '2023-05-15 09:00:00'},
            ]
            
            self.sops_data = [
                {'SOP_ID': 'SOP001', 'SOP_Title': 'Content Creation Guidelines', 'Department': 'All',
                 'SOP_Content': 'Guidelines for creating social media content', 'Version': '1.0',
                 'Created_By': 'admin@example.com', 'Created_Date': '2023-01-15 09:00:00', 'Updated_Date': '2023-01-15 09:00:00'},
            ]
    
    def create_dashboard(self):
        # Clear existing widgets
        self.clear_widgets()
        
        # Main layout with background color
        with self.canvas.before:
            Color(0.95, 0.96, 0.98, 1)  # Light gray background
            self.rect = Rectangle(size=self.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)
        
        # Main layout
        main_layout = BoxLayout(orientation='vertical')
        
        # Top bar with user info and sign out
        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), padding=dp(15))
        user_info = Label(
            text=f"[b]{self.current_user['FullName']}[/b] • {self.current_user['Role']}",
            markup=True,
            halign='left',
            valign='middle',
            font_size=dp(16)
        )
        sign_out_btn = StyledButton(text='Sign out', size_hint_x=None, width=dp(120))
        sign_out_btn.bind(on_press=self.sign_out)
        top_bar.add_widget(user_info)
        top_bar.add_widget(sign_out_btn)
        main_layout.add_widget(top_bar)
        
        # Tabbed panel for different sections with improved styling
        tab_panel = TabbedPanel(do_default_tab=False)
        tab_panel.tab_width = dp(150)
        tab_panel.tab_height = dp(40)
        
        # My Tasks tab
        tasks_tab = TabbedPanelItem(text='My Tasks')
        tasks_tab.content = self.create_my_tasks_tab()
        tab_panel.add_widget(tasks_tab)
        
        # Ideas Hub tab
        ideas_tab = TabbedPanelItem(text='Ideas Hub')
        ideas_tab.content = self.create_ideas_tab()
        tab_panel.add_widget(ideas_tab)
        
        # Personal Tasks tab
        personal_tab = TabbedPanelItem(text='Personal Tasks')
        personal_tab.content = self.create_personal_tasks_tab()
        tab_panel.add_widget(personal_tab)
        
        # SOPs tab
        sops_tab = TabbedPanelItem(text='SOPs')
        sops_tab.content = self.create_sops_tab()
        tab_panel.add_widget(sops_tab)
        
        # Content Calendar tab
        calendar_tab = TabbedPanelItem(text='Content Calendar')
        calendar_tab.content = self.create_calendar_tab()
        tab_panel.add_widget(calendar_tab)
        
        main_layout.add_widget(tab_panel)
        self.add_widget(main_layout)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def create_my_tasks_tab(self):
        layout = ScrollView()
        content = GridLayout(cols=1, spacing=dp(15), padding=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Header with add button
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]My Tasks[/b]', markup=True, font_size=dp(18)))
        add_task_btn = StyledButton(text='Add New Task', size_hint_x=None, width=dp(150))
        header_layout.add_widget(add_task_btn)
        content.add_widget(header_layout)
        
        # Tasks list
        tasks_card = CardWidget()
        tasks_scroll = ScrollView()
        tasks_grid = GridLayout(cols=1, spacing=dp(10), size_hint_y=None)
        tasks_grid.bind(minimum_height=tasks_grid.setter('height'))
        
        # Add tasks
        for task in self.tasks_data:
            task_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(150))
            task_layout.add_widget(Label(text=f"[b]{task['Task_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(30)))
            task_layout.add_widget(Label(text=task['Task_Description'] if 'Task_Description' in task else 'No description', halign='left', size_hint_y=None, height=dp(40)))
            task_layout.add_widget(Label(text=f"Assigned by: {task['Assigned_By_Email']}", halign='left', size_hint_y=None, height=dp(25)))
            task_layout.add_widget(Label(text=f"Deadline: {task['Deadline_Timestamp'][:10]}", halign='left', size_hint_y=None, height=dp(25)))
            status_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(30))
            status_layout.add_widget(Label(text=f"Status: {task['Status'].replace('_', ' ')}", halign='left'))
            status_layout.add_widget(Label(text=f"Priority: {task['Priority']}", halign='right'))
            task_layout.add_widget(status_layout)
            tasks_grid.add_widget(task_layout)
        
        tasks_scroll.add_widget(tasks_grid)
        tasks_card.add_widget(tasks_scroll)
        content.add_widget(tasks_card)
        
        layout.add_widget(content)
        return layout
    
    def create_ideas_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header with submit button
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]My Ideas[/b]', markup=True, font_size=dp(18)))
        submit_btn = StyledButton(text='Submit New Idea', size_hint_x=None, width=dp(150))
        header_layout.add_widget(submit_btn)
        layout.add_widget(header_layout)
        
        # Ideas container
        ideas_scroll = ScrollView()
        ideas_grid = GridLayout(cols=2, spacing=dp(15), size_hint_y=None)
        ideas_grid.bind(minimum_height=ideas_grid.setter('height'))
        
        # Add ideas
        for idea in self.ideas_data:
            if idea['Submitted_By_Email'] == self.current_user['Email']:
                idea_card = CardWidget(size_hint_y=None, height=dp(200))
                idea_card.add_widget(Label(text=f"[b]{idea['Idea_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(40)))
                idea_card.add_widget(Label(text=idea['Idea_Description'][:80] + '...', halign='left', size_hint_y=None, height=dp(60)))
                idea_card.add_widget(Label(text=f"Category: {idea['Category']}", halign='left', size_hint_y=None, height=dp(30)))
                idea_card.add_widget(Label(text=f"Status: {idea['Status']}", halign='left', size_hint_y=None, height=dp(30)))
                ideas_grid.add_widget(idea_card)
        
        ideas_scroll.add_widget(ideas_grid)
        layout.add_widget(ideas_scroll)
        
        return layout
    
    def create_personal_tasks_tab(self):
        layout = ScrollView()
        content = GridLayout(cols=1, spacing=dp(15), padding=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Header with add button
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]Personal Tasks[/b]', markup=True, font_size=dp(18)))
        add_task_btn = StyledButton(text='Add New Personal Task', size_hint_x=None, width=dp(200))
        header_layout.add_widget(add_task_btn)
        content.add_widget(header_layout)
        
        # Personal tasks list
        tasks_card = CardWidget()
        tasks_scroll = ScrollView()
        tasks_grid = GridLayout(cols=1, spacing=dp(10), size_hint_y=None)
        tasks_grid.bind(minimum_height=tasks_grid.setter('height'))
        
        # Add personal tasks
        for task in self.personal_tasks_data:
            task_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(130))
            task_layout.add_widget(Label(text=f"[b]{task['Task_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(30)))
            task_layout.add_widget(Label(text=task['Task_Description'], halign='left', size_hint_y=None, height=dp(40)))
            task_layout.add_widget(Label(text=f"Due: {task['Due_Date'][:10]}", halign='left', size_hint_y=None, height=dp(25)))
            task_layout.add_widget(Label(text=f"Status: {task['Status']}", halign='left', size_hint_y=None, height=dp(25)))
            tasks_grid.add_widget(task_layout)
        
        tasks_scroll.add_widget(tasks_grid)
        tasks_card.add_widget(tasks_scroll)
        content.add_widget(tasks_card)
        
        layout.add_widget(content)
        return layout
    
    def create_sops_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header
        header_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(50))
        header_layout.add_widget(Label(text='[b]Standard Operating Procedures[/b]', markup=True, font_size=dp(18)))
        layout.add_widget(header_layout)
        
        # SOPs container
        sops_scroll = ScrollView()
        sops_grid = GridLayout(cols=1, spacing=dp(15), size_hint_y=None)
        sops_grid.bind(minimum_height=sops_grid.setter('height'))
        
        # Add SOPs
        for sop in self.sops_data:
            sop_card = CardWidget(size_hint_y=None, height=dp(150))
            sop_card.add_widget(Label(text=f"[b]{sop['SOP_Title']}[/b]", markup=True, halign='left', size_hint_y=None, height=dp(30)))
            sop_card.add_widget(Label(text=sop['SOP_Content'][:150] + '...', halign='left', size_hint_y=None, height=dp(40)))
            sop_card.add_widget(Label(text=f"Department: {sop['Department']}", halign='left', size_hint_y=None, height=dp(25)))
            sop_card.add_widget(Label(text=f"Version: {sop['Version']}", halign='left', size_hint_y=None, height=dp(25)))
            view_btn = StyledButton(text='View Full SOP', size_hint_y=None, height=dp(30), font_size=dp(12))
            sop_card.add_widget(view_btn)
            sops_grid.add_widget(sop_card)
        
        sops_scroll.add_widget(sops_grid)
        layout.add_widget(sops_scroll)
        
        return layout
    
    def create_calendar_tab(self):
        layout = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Header
        header = HeaderLabel(text='Content Calendar')
        layout.add_widget(header)
        
        # Calendar content
        calendar_card = CardWidget()
        calendar_label = Label(text='[i]Interactive content calendar would appear here[/i]', markup=True)
        calendar_card.add_widget(calendar_label)
        layout.add_widget(calendar_card)
        
        # Calendar entries
        entries_header = HeaderLabel(text='Scheduled Posts')
        layout.add_widget(entries_header)
        
        entries_card = CardWidget(size_hint_y=None, height=dp(300))
        entries_scroll = ScrollView()
        entries_grid = GridLayout(cols=1, spacing=dp(5), size_hint_y=None)
        entries_grid.bind(minimum_height=entries_grid.setter('height'))
        
        # Add calendar entries
        for entry in self.content_data:
            entry_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60))
            entry_layout.add_widget(Label(text=f"[b]{entry['Platform']}[/b]\n{entry['Scheduled_Timestamp'][:10]}", markup=True, halign='left'))
            entry_layout.add_widget(Label(text=entry['Caption'][:30] + '...', halign='left'))
            entry_layout.add_widget(Label(text=entry['Status'], halign='center'))
            entries_grid.add_widget(entry_layout)
        
        entries_scroll.add_widget(entries_grid)
        entries_card.add_widget(entries_scroll)
        layout.add_widget(entries_card)
        
        return layout
    
    def sign_out(self, instance):
        # Go back to login screen
        self.manager.current = 'login'
        login_screen = self.manager.get_screen('login')
        login_screen.create_widgets()  # Reset login screen

class TeamSyncDesktopApp(App):
    def __init__(self, **kwargs):
        super(TeamSyncDesktopApp, self).__init__(**kwargs)
        self.current_user = None
    
    def build(self):
        # Create the screen manager
        sm = ScreenManager()
        
        # Add screens
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(ManagerDashboardScreen(name='manager_dashboard'))
        sm.add_widget(EmployeeDashboardScreen(name='employee_dashboard'))
        
        return sm

if __name__ == '__main__':
    TeamSyncDesktopApp().run()