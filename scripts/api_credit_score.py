# Simulated credit score API interaction
import time

def get_credit_score(user_id):
    print(f"Fetching score for user {user_id}...")
    time.sleep(1)
    print("Credit score: 782")

if __name__ == "__main__":
    get_credit_score("USER123")