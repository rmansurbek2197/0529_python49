from datetime import datetime, timedelta
import time

class AuctionTimer:
    def __init__(self, end_time):
        self.end_time = end_time

    def get_time_left(self):
        now = datetime.now()
        time_left = self.end_time - now
        return time_left

    def start_timer(self):
        while True:
            time_left = self.get_time_left()
            if time_left.total_seconds() <= 0:
                print("Auction has ended")
                break
            print(f"Time left: {time_left}")
            time.sleep(1)

def main():
    end_time = datetime.now() + timedelta(minutes=10)
    timer = AuctionTimer(end_time)
    timer.start_timer()

def get_user_input():
    print("Enter auction duration in minutes:")
    duration = int(input())
    return duration

def create_auction_timer():
    duration = get_user_input()
    end_time = datetime.now() + timedelta(minutes=duration)
    timer = AuctionTimer(end_time)
    return timer

def start_auction():
    timer = create_auction_timer()
    timer.start_timer()

def display_menu():
    print("Auction Timer Menu")
    print("1. Start Auction")
    print("2. Exit")

def main_menu():
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            start_auction()
        elif choice == "2":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()