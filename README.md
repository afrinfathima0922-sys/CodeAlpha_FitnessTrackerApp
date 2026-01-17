# 💪 Fitness Tracker App

A vibrant, feature-rich Fitness Tracker Web Application built with Python and Streamlit for CodeAlpha Internship Task 3.

## 🎯 Features

### Core Functionality
- **📊 Interactive Dashboard**: Real-time fitness statistics and progress visualization
- **➕ Activity Logging**: Easy-to-use form for adding daily fitness entries
- **📋 History View**: Complete log of all fitness activities with filtering options
- **💾 Persistent Storage**: SQLite database for reliable data persistence
- **📈 Data Visualization**: Beautiful charts showing your fitness journey

### Tracking Metrics
- Steps count
- Workout type (Cardio, Strength, Yoga, Running, Cycling, Swimming, etc.)
- Calories burned
- Workout duration
- Date tracking

### Visualizations
- **Line Chart**: Track steps over time
- **Bar Chart**: Visualize daily calories burned
- **Pie Chart**: Workout type distribution
- **Metric Cards**: Quick overview of total stats

## 🛠 Technologies Used

- **Python 3.7+**
- **Streamlit**: Web framework
- **SQLite3**: Database for data persistence
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive data visualizations
- **Custom CSS**: Vibrant gradient UI theme

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

Save all project files to your desired directory.

### 2. Install Required Packages

Open your terminal (VS Code Terminal or Command Prompt) and run:

```bash
pip install -r requirements.txt
```

Or install packages individually:

```bash
pip install streamlit pandas plotly
```

### 3. Run the Application

Navigate to the project directory and run:

```bash
streamlit run app.py
```

Or if using Python 3:

```bash
python -m streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 💡 How to Use

### Dashboard Tab 📊
- View your overall fitness statistics
- See total steps, calories burned, workout count, and average duration
- Visualize weekly progress with interactive charts
- Track workout type distribution

### Add Entry Tab ➕
1. Select the date of your activity
2. Enter the number of steps
3. Choose your workout type from the dropdown
4. Input calories burned
5. Set workout duration in minutes
6. Click "Save Activity" to log your entry
7. Data is automatically saved to the database

### View Logs Tab 📋
- See all your logged fitness activities
- Filter by workout type
- View summary statistics (total entries, latest entry, active days)
- Download your data as CSV for backup or analysis

## 📁 Project Structure

```
fitness-tracker/
│
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── .gitignore               # Git ignore file
└── fitness_tracker.db       # SQLite database (created automatically)
```

## 🎨 Design Features

### Visual Theme
- **Animated Gradient Background**: Purple, pink, and blue gradient with smooth animation
- **Glassmorphism Cards**: Frosted glass effect with backdrop blur
- **Hover Effects**: Interactive animations on cards and buttons
- **Rounded Corners**: Modern, soft design throughout
- **Custom Color Scheme**:
  - Primary: Purple gradient (#667eea to #764ba2)
  - Secondary: Pink to Blue (#f093fb to #4facfe)
  - Background: Animated multi-color gradient
  - Cards: White with transparency and blur

### UI Components
- **Tab Navigation**: Clean, pill-style tabs
- **Metric Cards**: Elevated cards with hover effects
- **Form Inputs**: Styled with custom borders and focus states
- **Buttons**: Gradient buttons with smooth animations
- **Charts**: Interactive Plotly visualizations with custom colors

## 🔧 Technical Implementation

### Database Schema

```sql
CREATE TABLE fitness_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    steps INTEGER NOT NULL,
    workout_type TEXT NOT NULL,
    calories INTEGER NOT NULL,
    duration INTEGER NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### Key Functions

- `init_db()`: Initialize SQLite database
- `add_fitness_entry()`: Add new fitness log
- `get_all_entries()`: Retrieve all entries
- `get_weekly_data()`: Get last 7 days of data
- `get_summary_stats()`: Calculate aggregate statistics

## 📊 Data Visualization Details

### 1. Steps Over Time (Line Chart)
- X-axis: Date
- Y-axis: Steps count
- Interactive hover with data points
- Custom purple color scheme

### 2. Calories Burned (Bar Chart)
- X-axis: Date
- Y-axis: Calories
- Color gradient from pink to blue
- Hover information for each bar

### 3. Workout Distribution (Pie Chart)
- Shows percentage of each workout type
- Interactive labels
- Inside text positioning

## 🐛 Troubleshooting

### App won't start?
```bash
# Make sure all dependencies are installed
pip install -r requirements.txt

# Check Python version
python --version  # Should be 3.7+
```

### Database errors?
- The database is created automatically on first run
- If you see database errors, delete `fitness_tracker.db` and restart the app

### Port already in use?
```bash
streamlit run app.py --server.port 8502
```

### Charts not displaying?
- Ensure Plotly is installed: `pip install plotly`
- Clear browser cache and refresh

## 📸 Features Showcase

### Dashboard
- 4 metric cards showing key statistics
- Animated gradient background
- Weekly progress charts
- Workout type distribution

### Add Entry Form
- Clean, two-column layout
- Date picker with validation
- Number inputs for steps, calories, and duration
- Dropdown for workout types
- Success animation on save

### View Logs
- Searchable data table
- Filter by workout type
- Download data as CSV
- Summary statistics

## 🎓 Learning Outcomes

This project demonstrates:
- Building full-stack web apps with Streamlit
- Database integration with SQLite
- Data persistence and CRUD operations
- Data visualization with Plotly
- Advanced CSS styling and animations
- State management in Streamlit
- Form handling and validation
- Responsive design principles

## 📈 Future Enhancements

Potential features to add:
- User authentication and profiles
- Goal setting and achievement tracking
- Weekly/monthly reports
- BMI calculator
- Water intake tracking
- Nutrition logging
- Social sharing features
- Mobile app version

## 🔐 Data Privacy

- All data is stored locally in SQLite database
- No external servers or cloud storage
- Your fitness data stays on your machine
- Export your data anytime as CSV

## 👨‍💻 Author

Created for **CodeAlpha Internship - Task 3: Fitness Tracker App**

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Visualizations powered by [Plotly](https://plotly.com/)
- Part of CodeAlpha Internship Program

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section
2. Ensure all dependencies are installed
3. Verify Python version compatibility
4. Check terminal for error messages

## 🌟 Tips for Best Experience

1. **Regular Logging**: Log your activities daily for best insights
2. **Varied Workouts**: Try different workout types to see distribution
3. **Set Goals**: Use the metrics to set and track fitness goals
4. **Export Data**: Regularly download your data as backup
5. **Weekly Review**: Check the dashboard every week to monitor progress

---

**Stay Fit, Stay Healthy! 💪**

Built with ❤️ using Streamlit for CodeAlpha Internship