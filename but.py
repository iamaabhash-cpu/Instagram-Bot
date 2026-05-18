from instagrapi import Client
import random
import time
import os
from datetime import datetime
username = "cheptoroti"
password = ""
target = ""
user_id = cl.user_id_from_username(target)
print(user_id)
MAX_FOLLOWS = 20
MAX_FOLLOWS_PER_ACCOUNT = 5
last_run_file = "last_run.txt"
today = datetime.now().strftime("%Y-%m-%d")
if os.path.exists(last_run_file):
    with open(last_run_file, "r") as f:
        last_run_date = f.read().strip()
    if last_run_date == today:
        print("Bot has already run today. Exiting...")
        exit()
cl = Client()
cl.login(username, password)
print("Login successful!")
cl.dump_settings("session.json")
print("Session saved!")
already_followed = set(cl.user_following(cl.user_id))
follows_done = 0
for target in targets:
    if follows_done >= MAX_FOLLOWS:
        break
    try:
        target_id = cl.user_id_from_username(target)
        followers = cl.user_followers(target_id)
        followers_list = list(followers.keys())
        random.shuffle(followers_list)
        for user_id in followers_list:
            if follows_done >= MAX_FOLLOWS:
                break
            if user_id in already_followed:
                continue
            try:
                cl.user_follow(user_id)
                username_followed = cl.user_info(user_id).username
                print(f"Followed {username_followed}")
                follows_done += 1
                time.sleep(random.randint(15, 60)) 
            except Exception as e:
                print(f"Failed to follow {user_id}: {e}")
    except Exception as e:
        print(f"Failed to get followers from {target}: {e}")
with open(last_run_file, "w") as f:
    f.write(today)
print(f"Bot finished. Total followed today: {follows_done}")
