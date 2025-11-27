"""Minimal test"""
import sys
import os
sys.path.insert(0, 'src')
os.chdir('src')

print("Starting test...")

try:
    from utils import log
    log("Utils imported OK")
    
    from data_loader import load_data
    log("Data loader imported OK")
    
    data = load_data()
    log(f"Data loaded: {len(data)} rows")
    
    print("\n✓ Basic functionality working!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
