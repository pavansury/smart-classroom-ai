#!/usr/bin/env python3
"""
Mode Switcher for Smart Classroom AI
Easily switch between testing (10s updates) and production (1h updates)
"""

import os

def show_current_mode():
    """Show current mode from config"""
    mode = os.getenv("CLASSROOM_MODE", "testing")
    
    print("=" * 70)
    print("  ⚙️  Smart Classroom AI - Mode Configuration")
    print("=" * 70)
    print()
    print(f"📍 Current Mode: {mode.upper()}")
    print()
    
    if mode == "testing":
        print("🧪 TESTING MODE:")
        print("   • Saves data every 10 seconds")
        print("   • Updates appear quickly in dashboard")
        print("   • Great for testing and demonstrations")
        print("   • NOT for production use (too many records)")
    else:
        print("🏭 PRODUCTION MODE:")
        print("   • Saves data every 1 hour")
        print("   • Efficient database storage")
        print("   • Suitable for real deployment")
        print("   • Less frequent updates")
    
    print()
    print("-" * 70)

def switch_mode():
    """Switch between modes"""
    show_current_mode()
    
    print()
    print("Available modes:")
    print("  1. Testing    - Save every 10 seconds (see updates immediately)")
    print("  2. Production - Save every 1 hour (for real use)")
    print("  3. Cancel")
    print()
    
    choice = input("Select mode (1-3): ").strip()
    
    if choice == "1":
        new_mode = "testing"
    elif choice == "2":
        new_mode = "production"
    else:
        print("\n❌ Cancelled")
        return
    
    # Update environment variable for current session
    os.environ["CLASSROOM_MODE"] = new_mode
    
    # Create/update .env file for persistence
    env_file = ".env"
    try:
        with open(env_file, "w") as f:
            f.write(f"CLASSROOM_MODE={new_mode}\n")
        print(f"\n✅ Mode switched to: {new_mode.upper()}")
        print(f"   Configuration saved to {env_file}")
        print()
        print("📝 To apply changes:")
        print("   1. Stop any running detection/dashboard")
        print("   2. Run: ./start.sh live")
        print()
    except Exception as e:
        print(f"\n❌ Error saving config: {e}")
        print("\nAlternative: Manually edit app/config.py")
        print(f"   Change MODE = 'testing' to MODE = '{new_mode}'")

def main():
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "show":
            show_current_mode()
        elif sys.argv[1] == "testing":
            os.environ["CLASSROOM_MODE"] = "testing"
            with open(".env", "w") as f:
                f.write("CLASSROOM_MODE=testing\n")
            print("✅ Switched to TESTING mode (10-second updates)")
        elif sys.argv[1] == "production":
            os.environ["CLASSROOM_MODE"] = "production"
            with open(".env", "w") as f:
                f.write("CLASSROOM_MODE=production\n")
            print("✅ Switched to PRODUCTION mode (1-hour updates)")
        else:
            print("Usage: python switch_mode.py [show|testing|production]")
    else:
        switch_mode()

if __name__ == "__main__":
    main()
