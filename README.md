# Smart Gym Workout Scheduler
### *"Plan smart. Train smarter."*

Smart Gym Workout Scheduler is an intelligent workout-planning system that automatically generates a personalized 7-day gym routine based on your preferred starting muscle group and daily workout duration.

It uses optimized algorithms to pick the best exercises from a curated database and displays them inside a smooth, responsive, modern UI.

This project is built using Flask + Python + JSON with a rich set of exercises including images and video tutorials.

## Features
### **Smart Exercise Selection Engine**
- Selects exercises using a Greedy algorithm to fit within daily duration
- Uses Horspool’s substring search for accurate muscle-group matching
- Automatically rotates muscle groups for a balanced weekly plan
- Provides a complete 7-day structured workout schedule
- Includes clickable video tutorials for every exercise

### **Modern & Responsive UI**
- Clean Montserrat-based theme
- Dark & Light mode toggle
- Smooth card animations & hover effects
- Responsive grid layout for all screen sizes
- Exercise cards with image, description, muscle group & duration
- Rich Exercise Library
- 70+ exercises across all major muscle groups
- Each includes: Image, Duration, Description, Muscle group, YouTube link

### **Simple Local Setup**
- Runs entirely on your local machine.
- No API keys. No costs. No dependencies beyond Flask.

## Tech Stack
| Layer	| Technology |
|------|------------|
| Backend	| Flask (Python) |
| Algorithm	| Greedy + Horspool Search |
| Data	| JSON Exercise Dataset |
| Frontend	| HTML, CSS, JavaScript |
| UX	| Animations, theme toggle, responsive cards |
