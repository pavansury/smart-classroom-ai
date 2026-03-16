"""
Helper utility functions for Smart Classroom AI System
"""

from datetime import datetime
import csv
import os
import json


def get_timestamp():
    """Get current timestamp in readable format"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_date():
    """Get current date"""
    return datetime.now().strftime("%Y-%m-%d")


def get_time():
    """Get current time"""
    return datetime.now().strftime("%H:%M:%S")


def save_to_csv(filepath, data):
    """
    Save attendance data to CSV file
    
    Args:
        filepath: Path to CSV file
        data: Dictionary containing timestamp and student_count
    """
    file_exists = os.path.isfile(filepath)
    
    with open(filepath, 'a', newline='') as f:
        writer = csv.writer(f)
        
        # Write header if file doesn't exist
        if not file_exists:
            writer.writerow(['timestamp', 'date', 'time', 'student_count'])
        
        writer.writerow([
            data.get('timestamp', get_timestamp()),
            data.get('date', get_date()),
            data.get('time', get_time()),
            data.get('student_count', 0)
        ])


def read_csv(filepath):
    """
    Read attendance data from CSV file
    
    Args:
        filepath: Path to CSV file
        
    Returns:
        List of dictionaries containing attendance records
    """
    if not os.path.exists(filepath):
        return []
    
    data = []
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    
    return data


def filter_small_detections(detections, min_size=50):
    """
    Filter out small detections that might be noise
    
    Args:
        detections: List of bounding boxes [x1, y1, x2, y2]
        min_size: Minimum width or height in pixels
        
    Returns:
        Filtered list of detections
    """
    filtered = []
    
    for (x1, y1, x2, y2) in detections:
        width = x2 - x1
        height = y2 - y1
        
        if width >= min_size and height >= min_size:
            filtered.append([x1, y1, x2, y2])
    
    return filtered


def calculate_statistics(attendance_data):
    """
    Calculate attendance statistics
    
    Args:
        attendance_data: List of dictionaries with attendance records
        
    Returns:
        Dictionary with statistics
    """
    if not attendance_data:
        return {
            'total_records': 0,
            'average_attendance': 0,
            'max_attendance': 0,
            'min_attendance': 0
        }
    
    counts = [int(record['student_count']) for record in attendance_data]
    
    return {
        'total_records': len(counts),
        'average_attendance': sum(counts) / len(counts),
        'max_attendance': max(counts),
        'min_attendance': min(counts)
    }


def save_session_log(filepath, session_data):
    """
    Save session log in JSON format
    
    Args:
        filepath: Path to JSON file
        session_data: Dictionary containing session information
    """
    with open(filepath, 'w') as f:
        json.dump(session_data, f, indent=4)


def format_time_series(attendance_data):
    """
    Format attendance data for time series visualization
    
    Args:
        attendance_data: List of dictionaries with attendance records
        
    Returns:
        Lists of timestamps and counts
    """
    if not attendance_data:
        return [], []
    
    timestamps = [record['timestamp'] for record in attendance_data]
    counts = [int(record['student_count']) for record in attendance_data]
    
    return timestamps, counts
